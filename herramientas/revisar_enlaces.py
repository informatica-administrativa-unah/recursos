"""Revisa que los enlaces de README.md sigan vivos.

Uso:  python herramientas/revisar_enlaces.py
Sale con error solo si un enlace da 404 o 410 o no responde.
Los 403 y 429 se avisan pero no fallan: muchos sitios bloquean a los programas.
Los 5xx se reintentan una vez; si siguen, se avisan (suelen ser caídas pasajeras).
Solo usa la biblioteca estándar de Python.
"""
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENLACE = re.compile(r"\]\((https?://[^)\s]+)\)")
AVISAR = {401, 403, 405, 429, 999}


def estado(url):
    cabeza = {"User-Agent": "Mozilla/5.0 (revisor de enlaces de la comunidad)"}
    for metodo in ("HEAD", "GET"):
        pedido = urllib.request.Request(url, headers=cabeza, method=metodo)
        try:
            with urllib.request.urlopen(pedido, timeout=20) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if metodo == "HEAD" and e.code in AVISAR | {404, 400, 501}:
                continue
            return url, e.code
        except Exception as e:  # sin conexión, certificado, tiempo agotado
            if metodo == "GET":
                return url, type(e).__name__
    return url, "sin respuesta"


def main():
    texto = (RAIZ / "README.md").read_text(encoding="utf-8")
    urls = sorted(set(ENLACE.findall(texto)))
    with ThreadPoolExecutor(max_workers=8) as pool:
        resultados = list(pool.map(estado, urls))
    # Un 5xx suele ser pasajero (GitHub responde 503 a los runners con muchas visitas):
    # se reintenta uno por uno con pausa, y si sigue igual se avisa en vez de fallar.
    for i, (u, s) in enumerate(resultados):
        if isinstance(s, int) and s >= 500:
            time.sleep(5)
            resultados[i] = estado(u)
    for u, s in resultados:
        if isinstance(s, int) and s >= 500:
            AVISAR.add(s)
    malos = [(u, s) for u, s in resultados if not (isinstance(s, int) and (s < 400 or s in AVISAR))]
    avisos = [(u, s) for u, s in resultados if isinstance(s, int) and s in AVISAR]
    for u, s in avisos:
        print(f"AVISO {s}  {u}  (puede ser que el sitio bloquee programas; abrilo a mano)")
    for u, s in malos:
        print(f"ROTO  {s}  {u}")
    print(f"\n{len(urls)} enlaces, {len(malos)} rotos, {len(avisos)} para mirar a mano.")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
