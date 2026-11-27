TOOL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
python3 -m pip install --quiet -r "$TOOL_DIR/requirements.txt" || python3 -m pip install --quiet --break-system-packages -r "$TOOL_DIR/requirements.txt"
