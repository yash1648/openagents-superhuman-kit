"""
Super-Human MCP Server.
Shim that imports from the canonical location.
"""

import sys
from pathlib import Path

# Add kit root to path for imports
_kit_dir = Path(__file__).resolve().parent.parent
if str(_kit_dir) not in sys.path:
    sys.path.insert(0, str(_kit_dir))

# Import and re-export main from mcp/superhuman_server.py
_mcp_path = _kit_dir / "mcp" / "superhuman_server.py"
_spec = importlib.util.spec_from_file_location("superhuman_server", _mcp_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

main = _module.main
