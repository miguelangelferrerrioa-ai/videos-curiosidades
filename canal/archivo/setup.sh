#!/usr/bin/env bash
# Prepara una sesión nueva: entorno de Python para el motor + las skills de Claude Code que usamos.
#   ./setup.sh            -> entorno + skills
#   ./setup.sh alinear    -> además, lo necesario para alinear una voz de ElevenLabs en un solo archivo
set -uo pipefail
cd "$(dirname "$0")"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q numpy scipy soundfile pillow yt-dlp && echo "entorno ok"
npm install --silent --no-audit --no-fund && echo "mapas ok"  # world-atlas + d3-geo (mapas en render.js)
motor/sfx_cc0.sh  # efectos CC0 de Hugging Face (614 sonidos) -> motor/sfx/cc0/
mkdir -p .modelos  # Real-ESRGAN (superresolución x4 de las imágenes, motor/escalar.py)
[ -f .modelos/realesr-general-x4v3.pth ] || curl -fsSL -o .modelos/realesr-general-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
[ -f .modelos/realesr-general-x4v3.pth ] && echo "escalado ok"
if [ "${1:-}" = "voz" ]; then  # clon de voz en CPU (motor/voz_local.py)
  [ -x .venv-voz/bin/python ] || python3 -m venv .venv-voz
  .venv-voz/bin/pip install -q chatterbox-tts "setuptools<81" faster-whisper && echo "voz ok"
  # earshot con oídos (modelos CLAP + AST): describir, comparar, timeline del audio
  [ -d .earshot ] || git clone -q --depth 1 https://github.com/Leonxlnx/earshot.git .earshot
  .venv-voz/bin/pip install -q --no-deps -e .earshot && .venv-voz/bin/pip install -q pyloudnorm scikit-learn soxr matplotlib pillow && echo "earshot ok"
fi
if [ "${1:-}" = "alinear" ]; then
  .venv/bin/pip install -q librosa kokoro-onnx
  mkdir -p .modelos && cd .modelos
  for f in kokoro-v1.0.onnx voices-v1.0.bin; do
    [ -f $f ] || curl -fsSL -O "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
  done
  cd .. && echo "alineado ok"
fi
# --- skills ---
SK="${HOME}/.claude/skills"; T=$(mktemp -d); mkdir -p "$SK" "${HOME}/.claude/youtube"
git clone -q --depth 1 https://github.com/Jakeschincariol/youtube-agent-skill.git "$T/yt" && for k in yt-script yt-viral yt-package yt-seo; do cp -r "$T/yt/skills/$k" "$SK/"; done && echo "skills yt ok"
git clone -q --depth 1 https://github.com/Leonxlnx/earshot.git "$T/ea" && cp -r "$T"/ea/skills/earshot "$SK/" && echo "skills earshot ok"
git clone -q --depth 1 https://github.com/obra/superpowers.git "$T/sp" && cp -r "$T"/sp/skills/verification-before-completion "$T"/sp/skills/systematic-debugging "$SK/" && echo "skills superpowers ok"
git clone -q --depth 1 https://github.com/JuliusBrussee/caveman.git "$T/cv" && cp -r "$T"/cv/skills/caveman "$SK/" && echo "skill caveman ok"
for r in tiktok-reel-hook-generator ai-video-storyboard-skill ai-video-prompt-enhancer; do git clone -q --depth 1 "https://github.com/aicontentskills/$r.git" "$T/acs_$r"; done
cp -r "$T/acs_tiktok-reel-hook-generator" "$SK/tiktok-reel-hook-generator" && cp -r "$T/acs_ai-video-storyboard-skill" "$SK/ai-video-storyboard" && cp -r "$T/acs_ai-video-prompt-enhancer" "$SK/ai-video-prompt-enhancer" && echo "skills aicontentskills ok"
cp -r skills/viral-hooks skills/viral-captions-and-ctas skills/tendencias "$SK/" && echo "skills viral ok"
cp canal/voice.md "${HOME}/.claude/youtube/voice.md"
rm -rf "$T"
