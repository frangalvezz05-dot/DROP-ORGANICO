#!/usr/bin/env python3
"""Evaluador del buscador de producto de Trebolly (método v2 + fase de ola).

Uso:
  python evaluar.py trebolly/busquedas/AAAA-MM-DD.json      (o .csv)
  python evaluar.py --visto "nombre del producto"           (¿ya lo miramos?)
  python evaluar.py --prueba                                (autocomprobación)

Escribe al lado: AAAA-MM-DD-evaluado.csv y AAAA-MM-DD-informe.md,
y actualiza trebolly/busquedas/vistos.json. Solo biblioteca estándar.
"""
import csv
import json
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

try:  # consola de Windows: que no falle con € o tildes
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

AQUI = Path(__file__).resolve().parent
CFG = json.loads((AQUI / "config.json").read_text(encoding="utf-8"))
FIJO = (CFG["dropea_preparacion"] + CFG["dropea_envio"]) * (1 + CFG["iva_servicios"])

FASES = {  # puntos de ola para ordenar (0-35)
    "FUERA_NO_AQUI": 35, "EMERGENTE": 32, "SUBIENDO": 28,
    "ESTABLE": 18, "PICO": 10, "SATURADO": 0, "SIN_DATOS": 8,
}
ORG = ["O1", "O2", "O3", "O4", "O5", "O6", "O7"]
META = ["M1", "M2", "M3", "M4", "M5", "M6", "M7"]


# ---------- utilidades ----------
def num(v):
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).replace("€", "").replace("$", "").strip()
    if not s:
        return None
    s = s.lower().replace(" ", "")
    mult = 1
    if s.endswith("k"):
        mult, s = 1_000, s[:-1]
    elif s.endswith("m"):
        mult, s = 1_000_000, s[:-1]
    if s.count(",") == 1 and s.count(".") == 0:
        s = s.replace(",", ".")
    s = s.replace(",", "")
    try:
        return float(s) * mult
    except ValueError:
        return None


def sino(v):
    if isinstance(v, bool):
        return "si" if v else "no"
    v = str(v or "").strip().lower()
    if v in ("si", "sí", "s", "yes", "y", "1", "x", "ok", "true"):
        return "si"
    if v in ("no", "n", "0", "false"):
        return "no"
    return ""


def clave(nombre):
    t = unicodedata.normalize("NFKD", str(nombre or "").lower())
    t = "".join(c for c in t if c.isalnum() or c == " ")
    return " ".join(sorted(w for w in t.split() if len(w) > 2))


def r90(x):
    return max(round(x) - 0.10, 0.90)


def margen(precio, coste, unidades=1, extra=0.0):
    return (precio / (1 + CFG["iva_venta"]) - (CFG["pasarela_pct"] * precio + CFG["pasarela_fijo"])
            - FIJO - extra - coste * (1 + CFG.get("iva_coste_no_recuperable", 0)) * unidades)


# ---------- fase de la ola ----------
def fase_ola(f):
    cuentas = num(f.get("cuentas_es_30d"))
    v14 = num(f.get("videos_100k_14d"))
    dias = num(f.get("dias_desde_primer_viral_es"))
    an_es = num(f.get("anunciantes_es"))
    an_new = num(f.get("anunciantes_es_nuevos_14d"))
    an_fuera = num(f.get("anunciantes_fuera"))
    trends = str(f.get("trends") or "").strip().lower()
    barata = sino(f.get("copia_barata"))
    movers = sino(f.get("amazon_movers"))
    datos = [x for x in (cuentas, v14, dias, an_es, an_new, an_fuera) if x is not None]
    if not datos and not trends:
        return "SIN_DATOS", "sin datos de ola"
    if trends.startswith("baj") and not (v14 or 0):
        return "SATURADO", "Trends baja y ningún vídeo de 100k en 14 días"
    if (cuentas or 0) >= 7 or (an_es or 0) >= 15 or (barata == "si" and (cuentas or 0) >= 4):
        return "PICO", "muchas cuentas o anunciantes, o copia barata a la vista"
    if (cuentas or 0) <= 2 and (an_fuera or 0) >= 3:
        return "FUERA_NO_AQUI", "funciona fuera y casi nadie lo hace en España"
    if 1 <= (cuentas or 0) <= 3 and ((dias is not None and dias <= 30) or (an_new or 0) >= 1 or movers == "si"):
        return "EMERGENTE", "pocas cuentas y empezó hace poco"
    if 3 <= (cuentas or 0) <= 6 and ((v14 or 0) >= 2 or trends.startswith("sub") or (an_new or 0) >= 2):
        return "SUBIENDO", "varias cuentas y sigue creciendo"
    return "ESTABLE", "demanda continua, sin pico claro"


# ---------- evaluación ----------
def evaluar(f):
    out = dict(f)
    carril = str(f.get("carril") or "organico").strip().lower().replace("á", "a")
    es_org = carril.startswith("org")
    precio, coste = num(f.get("precio_nuestro")), num(f.get("coste"))
    extra = CFG["extra_envio_cj"] if any(p in str(f.get("proveedor") or "").lower() for p in ("cj", "aliexpress")) else 0.0
    c = {}
    media = s = None
    if precio and coste is not None:
        s = margen(precio, coste, 1, extra)
        p2, p3 = r90(precio * CFG["pack2_multiplicador"]), r90(precio * CFG["pack3_multiplicador"])
        m2, m3 = margen(p2, coste, 2, extra), margen(p3, coste, 3, extra)
        mix = CFG["reparto_1_2_3"]
        media = mix[0] * s + mix[1] * m2 + mix[2] * m3
        out.update(margen_suelto=round(s, 1), pack2=f"{p2:.2f} € → {m2:.1f}", pack3=f"{p3:.2f} € → {m3:.1f}",
                   margen_medio=round(media, 1),
                   coste_max_organico=round(margen(precio, 0, 1, extra) - CFG["organico_margen_suelto_min"], 2),
                   coste_max_meta=round(margen(precio, 0, 1, extra) - CFG["meta_margen_min"], 2))
        c["O1"] = "si" if (s >= CFG["organico_margen_suelto_min"] and media >= CFG["organico_margen_medio_min"]) else "no"
        c["M1"] = "si" if s >= CFG["meta_margen_min"] else "no"
    else:
        c["O1"] = c["M1"] = ""
        if precio:  # sin coste: al menos el techo de coste para que pase
            out.update(coste_max_organico=round(margen(precio, 0, 1, extra) - CFG["organico_margen_suelto_min"], 2),
                       coste_max_meta=round(margen(precio, 0, 1, extra) - CFG["meta_margen_min"], 2))
    cd, cb = num(f.get("com_donde")), num(f.get("com_mas_barato"))
    c["O3"] = ("si" if (cb < 3 and cb < cd) else "no") if (cd is not None and cb is not None) else sino(f.get("O3"))
    ref = num(f.get("precio_amazon_lidl"))
    c["M2"] = ("si" if (ref is None or ref >= precio / 2) else "no") if precio else ""
    for k in ("O2", "O4", "O5", "O6", "M3", "M4", "M5", "M6"):
        c[k] = sino(f.get(k))
    fase, motivo = fase_ola(f)
    angulo = str(f.get("angulo_nuevo") or "").strip()
    if fase == "SATURADO":
        c["O7"] = c["M7"] = "no"
    elif fase == "PICO":
        c["O7"] = "si" if angulo else "no"      # en pico solo entra con público o ángulo nuevo (Marc 8eo_7E1fiSA)
        c["M7"] = "si" if angulo else "no"
    elif fase == "SIN_DATOS":
        c["O7"] = c["M7"] = ""
    else:
        c["O7"] = "si"
        c["M7"] = "no" if fase == "EMERGENTE" and (num(f.get("anunciantes_es")) or 0) < 3 else "si"
    senales = int(num(f.get("senales")) or 0)
    claves = ORG if es_org else META
    falla = [k for k in claves if c[k] == "no"]
    falta = [k for k in claves if c[k] == ""]
    if falla:
        ver = "NO PASA (" + ", ".join(falla) + ")"
    elif falta:
        ver = "FALTAN DATOS (" + ", ".join(falta) + ")"
    elif senales < CFG["senales_min"]:
        ver = f"FALTAN SEÑALES ({senales} de {CFG['senales_min']})"
    else:
        ver = "FINALISTA"
    # nota 0-100 (transparente): ola 35 + margen 25 + señales 20 + entrega 10 + demo 10
    m_ref = (media if es_org else s) or 0
    base = CFG["organico_margen_medio_min"] if es_org else CFG["meta_margen_min"]
    p_margen = max(0, min(25, 10 + (m_ref - base) * 1.5)) if m_ref else 0
    dias_env = num(f.get("dias_envio"))
    p_entrega = 10 if (dias_env is not None and dias_env <= 3) else 5 if (dias_env is not None and dias_env <= 9) else 0
    p_demo = 10 if "ia" in str(f.get("demo") or f.get("O4_tipo") or "").lower() else 5
    nota = round(FASES[fase] + p_margen + min(senales, 4) * 5 + p_entrega + p_demo)
    out.update({k: c[k] for k in claves}, fase_ola=fase, motivo_ola=motivo, nota=nota, veredicto=ver)
    orden = (0 if ver == "FINALISTA" else 1 if ver.startswith("FALTAN") else 2, -nota)
    return out, orden


# ---------- entrada / salida ----------
def leer(ruta):
    if ruta.suffix.lower() == ".json":
        datos = json.loads(ruta.read_text(encoding="utf-8-sig"))
        return [d for d in (datos.get("candidatos", []) if isinstance(datos, dict) else datos)
                if str(d.get("producto") or "").strip()]
    with ruta.open(encoding="utf-8-sig", newline="") as fh:
        return [r for r in csv.DictReader(fh) if (r.get("producto") or "").strip()]


def vistos_ruta(ruta):
    for p in [ruta.parent, *ruta.parents]:
        if p.name == "busquedas":
            return p / "vistos.json"
    return ruta.parent / "vistos.json"


def guardar_vistos(ruta_v, filas):
    try:
        vistos = json.loads(ruta_v.read_text(encoding="utf-8")) if ruta_v.exists() else {}
    except ValueError:
        vistos = {}
    hoy = date.today().isoformat()
    for f in filas:
        vistos[clave(f["producto"])] = {"producto": f["producto"], "fecha": hoy, "veredicto": f["veredicto"],
                                        "fase_ola": f["fase_ola"], "nota": f["nota"]}
    ruta_v.write_text(json.dumps(vistos, ensure_ascii=False, indent=1), encoding="utf-8")


def consultar_visto(nombre, ruta_v):
    if not ruta_v.exists():
        return "NUEVO"
    todos = json.loads(ruta_v.read_text(encoding="utf-8"))
    buscadas = set(clave(nombre).split())
    mejor, v = 0.0, None
    for k, item in todos.items():  # parecido por palabras en común (Jaccard)
        palabras = set(k.split())
        if buscadas and palabras:
            j = len(buscadas & palabras) / len(buscadas | palabras)
            if j > mejor:
                mejor, v = j, item
    if mejor < 0.5:
        return "NUEVO"
    dias = (date.today() - datetime.fromisoformat(v["fecha"]).date()).days
    if dias >= CFG["revisar_vistos_tras_dias"]:
        return f"REVISAR (visto hace {dias} días: {v['veredicto']}, ola {v['fase_ola']})"
    return f"YA VISTO hace {dias} días: {v['veredicto']}, ola {v['fase_ola']} → saltar"


def informe(ruta, filas):
    fin = [f for f in filas if f["veredicto"] == "FINALISTA"]
    L = [f"# Informe de búsqueda · {ruta.stem}", "",
         f"Candidatos: {len(filas)} · finalistas: {len(fin)} · "
         f"faltan datos: {sum(f['veredicto'].startswith('FALTAN') for f in filas)} · "
         f"no pasan: {sum(f['veredicto'].startswith('NO') for f in filas)}", "",
         "| # | Producto | Carril | Ola | Nota | Precio | Coste | Suelto | Media | Señales | Veredicto |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, f in enumerate(filas, 1):
        L.append(f"| {i} | {f.get('producto','')} | {f.get('carril','')} | {f['fase_ola']} | {f['nota']} | "
                 f"{f.get('precio_nuestro','')} | {f.get('coste','')} | {f.get('margen_suelto','—')} | "
                 f"{f.get('margen_medio','—')} | {f.get('senales',0)} | {f['veredicto']} |")
    tumbados = {}
    for f in filas:
        if f["veredicto"].startswith("NO PASA"):
            for k in f["veredicto"][9:-1].split(", "):
                tumbados[k] = tumbados.get(k, 0) + 1
    if tumbados:
        L += ["", "Filtros que más tumban: " + ", ".join(f"{k} ({n})" for k, n in sorted(tumbados.items(), key=lambda x: -x[1]))]
    L += ["", "Fases de ola y pesos de la nota: estimación inicial, a recalibrar con los lanzamientos.", "Márgenes con la fórmula de los socios (config.json). CJ/AliExpress suman "
          f"{CFG['extra_envio_cj']} € de envío y aduana [ESTIMACIÓN]. Packs a {CFG['pack2_multiplicador']}× y "
          f"{CFG['pack3_multiplicador']}×, reparto {CFG['reparto_1_2_3']} [SUPUESTO].",
          "Nota 0-100 = ola (35) + margen (25) + señales (20) + entrega (10) + demo con IA (10)."]
    return "\n".join(L) + "\n"


def procesar(ruta):
    filas = [e[0] for e in sorted((evaluar(f) for f in leer(ruta)), key=lambda t: t[1])]
    if not filas:
        sys.exit("No hay candidatos con 'producto' en el archivo.")
    campos = []
    for f in filas:
        for k in f:
            if k not in campos:
                campos.append(k)
    base = ruta.with_suffix("")
    with open(f"{base}-evaluado.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    texto = informe(ruta, filas)
    Path(f"{base}-informe.md").write_text(texto, encoding="utf-8")
    guardar_vistos(vistos_ruta(ruta), filas)
    print(texto)
    print(f"Guardado: {base}-evaluado.csv, {base}-informe.md y vistos.json")


def prueba():
    casos = [
        ({"producto": "Quitapelos", "carril": "organico", "precio_nuestro": 29.9, "coste": 3.4, "proveedor": "Dropea",
          "dias_envio": 2, "com_donde": 12, "com_mas_barato": 2, "O2": "si", "O4": "si", "O5": "si", "O6": "si",
          "cuentas_es_30d": 3, "videos_100k_14d": 2, "trends": "sube", "senales": 3, "demo": "muestra"}, "FINALISTA"),
        ({"producto": "Kit coche", "carril": "organico", "precio_nuestro": 39.9, "coste": 8, "proveedor": "Dropea",
          "precio_amazon_lidl": 9.99, "com_donde": 1, "com_mas_barato": 6, "O2": "no", "O4": "no", "O5": "si",
          "O6": "si", "senales": 1}, "NO PASA"),
        ({"producto": "Cabezal ducha", "carril": "meta", "precio_nuestro": 59.95, "coste": 12, "proveedor": "CJ",
          "precio_amazon_lidl": 20, "M3": "si", "M4": "si", "M5": "si", "M6": "si", "senales": 2}, "NO PASA"),
        ({"producto": "Collar láser", "carril": "organico", "precio_nuestro": 34.9, "coste": 6, "O2": "no",
          "trends": "baja", "videos_100k_14d": 0, "senales": 0}, "NO PASA"),
        ({"producto": "Idea de EE. UU.", "carril": "organico", "precio_nuestro": 29.9, "coste": 4, "proveedor": "Dropea",
          "dias_envio": 2, "com_donde": 9, "com_mas_barato": 0, "O2": "si", "O4": "si", "O5": "si", "O6": "si",
          "cuentas_es_30d": 0, "anunciantes_fuera": 5, "senales": 2, "demo": "IA"}, "FINALISTA"),
        ({"producto": "Producto en pico sin ángulo", "carril": "organico", "precio_nuestro": 29.9, "coste": 4,
          "com_donde": 9, "com_mas_barato": 1, "O2": "si", "O4": "si", "O5": "si", "O6": "si",
          "cuentas_es_30d": 9, "senales": 3}, "NO PASA"),
    ]
    ok = True
    for datos, esperado in casos:
        r, _ = evaluar(datos)
        bien = r["veredicto"].startswith(esperado)
        ok &= bien
        print(f"{'OK ' if bien else 'MAL'} {datos['producto']}: {r['veredicto']} · ola {r['fase_ola']} · nota {r['nota']}")
    print("TODO BIEN" if ok else "HAY FALLOS")
    return ok


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--prueba":
        sys.exit(0 if prueba() else 1)
    if a[0] == "--visto":
        raiz = Path.cwd() / "trebolly" / "busquedas" / "vistos.json"
        print(consultar_visto(" ".join(a[1:]), raiz))
        return
    procesar(Path(a[0]))


if __name__ == "__main__":
    main()
