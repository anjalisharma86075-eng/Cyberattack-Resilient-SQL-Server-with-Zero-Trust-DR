"""One-time lab setup.

    python setup_lab.py            # first run (safe to repeat)
    python setup_lab.py --reset    # fresh BankDB on both servers (vault + blockchain kept)
"""
from __future__ import annotations

import argparse
import sys

from core import auth, config, lab


def main() -> int:
    parser = argparse.ArgumentParser(description="Set up the Zero-Trust DR lab")
    parser.add_argument("--reset", action="store_true", help="drop and recreate BankDB on both servers")
    parser.add_argument("--no-backup", action="store_true", help="skip the first full backup")
    parser.add_argument("--reset-panel-users", action="store_true", help="recreate the 5 demo panel users")
    args = parser.parse_args()

    print("\nZero-Trust DR lab setup")
    print(f"  Primary   {config.NODES['primary']['container']}  {config.NODES['primary']['host']}:{config.NODES['primary']['port']}")
    print(f"  Secondary {config.NODES['secondary']['container']}  {config.NODES['secondary']['host']}:{config.NODES['secondary']['port']}\n")
    if args.reset_panel_users:
        auth.bootstrap(force=True)
    try:
        lab.setup(reset=args.reset, initial_backup=not args.no_backup)
    except Exception as exc:  # show a clean message, not a traceback
        print(f"\nSETUP FAILED: {exc}\n")
        print("Checklist: Docker Desktop running?  docker compose up -d done?  sa passwords in .env correct?")
        print("           ODBC Driver 18 for SQL Server installed (or pip install pymssql)?")
        return 1

    print("\nDone. Panel accounts (password, then the 6-digit authenticator code):")
    for username, _name, role, password in auth.DEMO_USERS:
        print(f"  {username:<9} {password:<13} {auth.ROLES[role]['label']}")
    if config.DEMO_MODE:
        print("\nDEMO_MODE=true: the login screen shows the current code. Set DEMO_MODE=false in .env and")
        print("scan the QR code under Access control to use a real authenticator app.")
    print("\nStart the panel:  streamlit run app.py\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
