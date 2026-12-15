"""Genera los textos de publicación y las miniaturas de portada para el Panel del canal.

Uso:  python motor/panel_sync.py            (todas las carpetas de videos/)
Salida: canal/panel/textos.json  y  canal/panel/p/<clave>.jpg
Clave = nombre de la carpeta (p. ej. «36-monowi»); los cortes de un largo: «34-c1» … «34-c7».
Después se publican junto a la página (ver canal/panel.md).
"""
import json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VID = RAIZ / "videos"
OUT = RAIZ / "canal" / "panel"
FFMPEG = RAIZ / "anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"

CAMPOS = {
    "titulo": ["Título YouTube", "Título"],
    "desc": ["Descripción"],
    "hashtags": ["Hashtags"],
    "comentario": ["Comentario fijado"],
    "tiktok": ["TikTok"],
}


def bloques(texto):
    """Devuelve {etiqueta: valor} de líneas «**Etiqueta:** valor» o encabezados «## Etiqueta»."""
    out, cur, buf = {}, None, []
    def cierra():
        if cur and cur not in out:
            out[cur] = "\n".join(buf).strip()
    for ln in texto.splitlines():
        m = re.match(r"^\*\*([^*]+?):\*\*\s*(.*)$", ln) or re.match(r"^#{2,3}\s+(.+?)\s*$", ln)
        if m:
            cierra()
            cur = m.group(1).strip()
            buf = [m.group(2)] if m.lastindex and m.lastindex >= 2 else []
        elif ln.startswith("⚠️") or ln.startswith("---"):
            cierra(); cur, buf = None, []
        elif cur is not None:
            buf.append(ln)
    cierra()
    return out


def campos(b):
    r = {}
    for k, labels in CAMPOS.items():
        for lab in labels:
            for key, val in b.items():
                if key.lower() == lab.lower() and val:
                    r[k] = re.sub(r"\n{3,}", "\n\n", val).strip()
                    break
            if k in r:
                break
    return r


def mini(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    w = 360 if "largo" in str(dst) else 240
    subprocess.run([str(FFMPEG), "-y", "-loglevel", "error", "-i", str(src), "-vf", f"scale={w}:-2", "-q:v", "6", str(dst)], check=True)


def main():
    textos = {}
    for d in sorted(p for p in VID.iterdir() if p.is_dir() and re.match(r"\d\d", p.name)):
        pub = d / "publicar.md"
        if pub.exists():
            c = campos(bloques(pub.read_text(encoding="utf-8")))
            if c:
                textos[d.name] = c
        if (d / "portada.jpg").exists():
            mini(d / "portada.jpg", OUT / "p" / f"{d.name}.jpg")
        # cortes verticales de un largo
        sh = d / "publicar_shorts.md"
        if sh.exists():
            num = d.name.split("-")[0]
            partes = re.split(r"^## (\d+) · .*$", sh.read_text(encoding="utf-8"), flags=re.M)
            for i in range(1, len(partes) - 1, 2):
                c = campos(bloques(partes[i + 1]))
                if c:
                    textos[f"{num}-c{partes[i]}"] = c
            ent = d / "shorts_entregar"
            for por in sorted(ent.glob("*_portada.jpg")) if ent.exists() else []:
                m = re.match(r"(?:\d+-)?(\d+)_", por.name)
                if not m:
                    continue
                n = int(m.group(1))
                mini(por, OUT / "p" / f"{num}-c{n}.jpg")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "textos.json").write_text(json.dumps(textos, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(textos)} vídeos con textos; miniaturas en {OUT / 'p'}")


if __name__ == "__main__":
    sys.exit(main())
