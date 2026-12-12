# Sourced by SWE-agent inside the container: never `exit`, never `set -e`.
TOOL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
RAG_PYTHON="/root/python3.11/bin/python3"
if [[ ! -x "$RAG_PYTHON" ]]; then
  RAG_PYTHON="python3"
fi
"$RAG_PYTHON" -m pip install --quiet -r "$TOOL_DIR/requirements.txt" || "$RAG_PYTHON" -m pip install --quiet --break-system-packages -r "$TOOL_DIR/requirements.txt"
if "$RAG_PYTHON" "$TOOL_DIR/src/combo.py" --needs-dense; then
  "$RAG_PYTHON" -m pip install --quiet -r "$TOOL_DIR/requirements-dense.txt" || "$RAG_PYTHON" -m pip install --quiet --break-system-packages -r "$TOOL_DIR/requirements-dense.txt"
fi
"$RAG_PYTHON" "$TOOL_DIR/src/prewarm.py" || echo "rag_tool prewarm FAILED"
