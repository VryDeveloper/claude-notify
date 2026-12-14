#!/bin/sh
# Acha um Python e roda o avisar.py (ou o painel, com "painel"). Se não houver
# Python, sai calado: o Claude segue com o fluxo normal do terminal.
DIR=$(dirname "$0")
SCRIPT="$DIR/avisar.py"
if [ "$1" = "painel" ]; then
  SCRIPT="$DIR/configurar.py"
  shift
fi
if [ -n "$CLAUDE_AVISOS_PYTHON" ]; then
  exec "$CLAUDE_AVISOS_PYTHON" "$SCRIPT" "$@"
fi
for p in python3 python py; do
  if command -v "$p" >/dev/null 2>&1 && "$p" -c "import tkinter" >/dev/null 2>&1; then
    exec "$p" "$SCRIPT" "$@"
  fi
done
cat >/dev/null
exit 0
