#!/usr/bin/env python3
"""CLI entrypoint for SAP Horizon UX linter (engine lives in src/sap_pptx/ux_lint.py)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from sap_pptx.ux_lint import main
if __name__ == "__main__":
    raise SystemExit(main())
