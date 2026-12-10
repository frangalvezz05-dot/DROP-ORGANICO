#!/usr/bin/env python3
"""Evalúa los candidatos de una búsqueda con el método v2 de Trebolly.

Uso:  python evaluar.py trebolly/busquedas/AAAA-MM-DD.csv
Escribe al lado AAAA-MM-DD-informe.md y AAAA-MM-DD-evaluado.csv.
Solo usa la biblioteca estándar de Python (funciona en Windows sin instalar nada).
"""
import csv
import sys
from pathlib import Path

FIJO = (1 + 3.86) * 1.18          # preparación + envío de Dropea, con IVA (fórmula de los socios)
MIX = (0.5, 0.4, 0.1)             # reparto supuesto: 1 unidad / pack de 2 / pack de 3


def num(v):
    try:
        return float(str(v).replace("€", "").replace(",", ".").strip())
    except (TypeError, ValueError):
        return None


def r90(x):
    return max(round(x) - 0.10, 0.90)


def margen(precio, coste, unidades=1, extra_envio=0.0):
    return precio / 1.21 - (0.021 * precio + 0.30) - FIJO - extra_envio - coste * unidades


def sino(v):
    v = str(v or "").strip().lower()
    if v in ("si", "sí", "s", "yes", "y", "1", "x", "ok"):
        return "si"
    if v in ("no", "n", "0"):
        return "no"
    return ""


def evaluar(f):
    carril = (f.get("carril") or "organico").strip().lower().replace("á", "a")
    precio = num(f.get("precio_nuestro"))
    coste = num(f.get("coste"))
    # Envío extra si el proveedor no es Dropea (CJ: ~5-7 € más con aduana, doc 1-dic)
    prov = (f.get("proveedor") or "").lower()
    extra = 6.0 if "cj" in prov else 0.0
    out = dict(f)
    checks = {}
    if precio and coste is not None:
        s = margen(precio, coste, 1, extra)
        p2, p3 = r90(precio * 1.45), r90(precio * 1.85)
        m2, m3 = margen(p2, coste, 2, extra), margen(p3, coste, 3, extra)
        media = MIX[0] * s + MIX[1] * m2 + MIX[2] * m3
        out.update(margen_suelto=f"{s:.1f}", pack2=f"{p2:.2f}->{m2:.1f}", pack3=f"{p3:.2f}->{m3:.1f}", margen_medio=f"{media:.1f}")
        checks["O1"] = "si" if (s >= 10 and media >= 15) else "no"
        checks["M1"] = "si" if s >= 35 else "no"
    else:
        checks["O1"] = checks["M1"] = ""
    # O3: prueba de comentarios
    cd, cb = num(f.get("com_donde")), num(f.get("com_mas_barato"))
    if cd is not None and cb is not None:
        checks["O3"] = "si" if (cb < 3 and cb < cd) else "no"
    else:
        checks["O3"] = sino(f.get("O3"))
    # M2: Amazon/Lidl del mismo artículo >= mitad de nuestro precio (vacío = no está)
    ref = num(f.get("precio_amazon_lidl"))
    if precio:
        checks["M2"] = "si" if (ref is None or ref >= precio / 2) else "no"
    else:
        checks["M2"] = ""
    for k in ("O2", "O4", "O5", "O6", "M3", "M4", "M5", "M6"):
        checks[k] = sino(f.get(k))
    senales = int(num(f.get("senales")) or 0)
    claves = ["O1", "O2", "O3", "O4", "O5", "O6"] if carril.startswith("org") else ["M1", "M2", "M3", "M4", "M5", "M6"]
    falla = [k for k in claves if checks[k] == "no"]
    falta = [k for k in claves if checks[k] == ""]
    if falla:
        veredicto = "NO PASA (" + ", ".join(falla) + ")"
    elif falta:
        veredicto = "FALTAN DATOS (" + ", ".join(falta) + ")"
    elif senales < 2:
        veredicto = f"FALTAN SEÑALES ({senales} de 2)"
    else:
        veredicto = "FINALISTA"
    for k, v in checks.items():
        out[k] = v
    out["veredicto"] = veredicto
    orden = (0 if veredicto == "FINALISTA" else 1 if veredicto.startswith("FALTAN") else 2,
             -senales, -(num(out.get("margen_medio")) or num(out.get("margen_suelto")) or 0))
    return out, orden


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: python evaluar.py ruta/al/archivo.csv")
    ruta = Path(sys.argv[1])
    with ruta.open(encoding="utf-8-sig", newline="") as fh:
        filas = [r for r in csv.DictReader(fh) if (r.get("producto") or "").strip()]
    evaluados = sorted((evaluar(f) for f in filas), key=lambda t: t[1])
    filas_ev = [e[0] for e in evaluados]
    campos = list(filas_ev[0].keys()) if filas_ev else []
    for f in filas_ev:
        for k in f:
            if k not in campos:
                campos.append(k)
    salida_csv = ruta.with_name(ruta.stem + "-evaluado.csv")
    with salida_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas_ev)
    fin = [f for f in filas_ev if f["veredicto"] == "FINALISTA"]
    lineas = [f"# Informe de búsqueda · {ruta.stem}", "",
              f"Candidatos: {len(filas_ev)} · finalistas: {len(fin)} · "
              f"con datos pendientes: {sum(f['veredicto'].startswith('FALTAN') for f in filas_ev)} · "
              f"descartados: {sum(f['veredicto'].startswith('NO') for f in filas_ev)}", "",
              "| # | Producto | Carril | Precio | Coste | Margen suelto | Margen medio | Señales | Veredicto |",
              "|---|---|---|---|---|---|---|---|---|"]
    for i, f in enumerate(filas_ev, 1):
        lineas.append(f"| {i} | {f.get('producto','')} | {f.get('carril','')} | {f.get('precio_nuestro','')} | "
                      f"{f.get('coste','')} | {f.get('margen_suelto','—')} | {f.get('margen_medio','—')} | "
                      f"{f.get('senales','0')} | {f['veredicto']} |")
    lineas += ["", "Margen calculado con la fórmula de los socios (Dropea; CJ suma unos 6 € de envío y aduana). "
               "Packs a 1,45× y 1,85× el precio, reparto 50/40/10 % (supuesto)."]
    salida_md = ruta.with_name(ruta.stem + "-informe.md")
    salida_md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("\n".join(lineas))
    print(f"\nGuardado: {salida_csv} y {salida_md}")


if __name__ == "__main__":
    main()
