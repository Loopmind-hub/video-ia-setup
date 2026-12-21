"""Prueba de búsqueda de videos para ejecutar desde el agente de escritorio."""
import argparse
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import build_opener, Request, HTTPRedirectHandler


class SinRedireccion(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def comprobar(provider, key, abrir):
    if not key:
        return False, "Pendiente: falta la clave."
    params = {"q": "ocean", "per_page": 3}
    headers = {"User-Agent": "Video-IA-Setup/1.0", "Accept": "application/json"}
    if provider == "pixabay":
        params["key"] = key
        endpoint = "https://pixabay.com/api/videos/"
        field = "hits"
        link = "https://pixabay.com/videos/id-"
    else:
        params = {"query": "ocean", "per_page": 3}
        headers["Authorization"] = key
        endpoint = "https://api.pexels.com/v1/videos/search"
        field = "videos"
        link = "https://www.pexels.com/video/"
    try:
        request = Request(endpoint + "?" + urlencode(params), headers=headers)
        with abrir(request, timeout=20) as response:
            items = json.load(response)[field]
        if not isinstance(items, list) or not items:
            return False, "Sin resultados verificables."
        video_id = items[0]["id"]
        if type(video_id) is not int or video_id < 1:
            return False, "Respuesta inesperada."
        return True, f"Conectado. Videos recibidos: {len(items)}. Ejemplo: {link}{video_id}/"
    except HTTPError as exc:
        if exc.code in (400, 401, 403):
            return False, f"HTTP {exc.code}. Revisa la clave, la cuenta y sus permisos."
        if exc.code == 429:
            return False, "HTTP 429. Espera a que se restablezca la cuota."
        return False, f"HTTP {exc.code}. Revisa el servicio antes de repetir."
    except (URLError, OSError, ValueError, TypeError, KeyError):
        return False, "No se pudo verificar. Revisa la conexión y el formato de la clave."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--provider", choices=["pexels", "pixabay"])
    args = parser.parse_args()
    providers = [args.provider] if args.provider else ["pixabay", "pexels"]
    names = {p: p.upper() + "_API_KEY" for p in providers}
    keys = {n: os.getenv(n, "") for n in names.values()}
    if args.env_file:
        try:
            for line in args.env_file.read_text(encoding="utf-8-sig").splitlines():
                name, sep, value = line.partition("=")
                if sep and name.strip() in keys:
                    keys[name.strip()] = value.strip()
        except (OSError, UnicodeError):
            print("No se pudo abrir el archivo de claves. Revisa su ruta y permisos.")
            return 1
    abrir = build_opener(SinRedireccion()).open
    passed = True
    for p in providers:
        ok, msg = comprobar(p, keys[names[p]], abrir)
        print(p.capitalize(), "—", msg)
        passed = passed and ok
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
