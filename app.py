"""Zero-Trust Disaster Recovery control panel for SQL Server.

Run:  streamlit run app.py
"""
from __future__ import annotations

import streamlit as st

st.set_page_config(page_title="Zero-Trust DR | BankDB", page_icon="🛡️", layout="wide",
                   initial_sidebar_state="expanded")

from core import auth, config, state  # noqa: E402
from ui import login, services, session, theme  # noqa: E402
from ui.pages import (access, attack_lab, backups, dashboard, banking, integrity,  # noqa: E402
                      recovery, settings, threats)

theme.inject()

if not session.user() or not session.enforce_timeout():
    login.render()
    st.stop()

u = session.user()
role = u["role"]
sched = services.scheduler()

PAGES = [
    ({"dashboard"}, dashboard.render, "Command center", ":material/shield_lock:", "command-center"),
    ({"banking"}, banking.render, "Banking", ":material/account_balance:", "banking"),
    ({"backup", "vault_view"}, backups.render, "Backups and vault", ":material/inventory_2:", "vault"),
    ({"dr_request", "dr_approve", "dr_execute"}, recovery.render, "Recovery and failover", ":material/settings_backup_restore:", "recovery"),
    ({"ledger_view"}, integrity.render, "Ledger and blockchain", ":material/link:", "ledger"),
    ({"audit_view"}, threats.render, "Audit and threats", ":material/policy:", "threats"),
    ({"attack_lab"}, attack_lab.render, "Attack lab", ":material/bug_report:", "attack-lab"),
    (None, access.render, "Access control", ":material/key:", "access"),
    ({"lab_admin"}, settings.render, "Lab settings", ":material/tune:", "settings"),
]
pages = [st.Page(fn, title=title, icon=icon, url_path=path)
         for perms, fn, title, icon, path in PAGES
         if perms is None or any(auth.can(role, p) for p in perms)]
nav = st.navigation(pages, position="sidebar")

with st.sidebar:
    theme.md(f'<div class="zt-side-user"><div class="n">{theme.esc(u["name"])}</div>'
             f'<div class="r">{theme.esc(auth.ROLES[role]["label"])}</div></div>')
    active = state.active_key()
    theme.md(f'Banking runs on {theme.chip(config.NODES[active]["label"], "brass")}')
    if auth.can(role, "backup"):
        on = st.toggle("Automatic log backups", value=sched.enabled,
                       help=f"Every {sched.interval}s the backup service ships a log backup to the vault.")
        if on != sched.enabled:
            sched.enabled = on
            state_word = "on" if on else "off"
            from core import chain
            chain.append("AUTO_BACKUP_TOGGLE", u["username"], role, {"enabled": on, "interval_s": sched.interval})
            st.toast(f"Automatic log backups turned {state_word}")
        if sched.enabled:
            st.caption(f"Last run {sched.last_run or 'pending'}: {sched.last_result}")
    if st.button("Sign out", width="stretch"):
        session.logout()
        st.rerun()

nav.run()
