# Zero-Trust Disaster Recovery for SQL Server

A working, tamper-proof disaster-recovery model for a banking database on SQL Server 2022.
Two SQL Server containers (production and DR site), an immutable backup vault, SQL Server
Ledger plus a signed DR blockchain, and a Zero-Trust control panel where no single person
can restore or fail over the database. An attack lab runs real ransomware, insider, SQL
injection and DDoS scenarios against the lab so every control can be seen working.

🛡️ Cyberattack-Resilient SQL Server with Zero-Trust DR Strategy

A cybersecurity-focused database protection and disaster recovery project designed to improve SQL Server resilience against ransomware, unauthorized access, insider threats and data loss.

📌 Project Overview

ZeroTrustDR is a demonstration platform that combines Zero-Trust security principles, encrypted database backups, blockchain-based integrity verification, role-based access control and disaster recovery mechanisms.

The project provides a centralized Streamlit dashboard to monitor database security, manage backups, simulate cyberattacks and perform controlled recovery operations.

🎯 Project Objectives

Protect SQL Server databases against cyberattacks.

Implement Zero-Trust access control.

Secure database backups using encryption.

Detect backup tampering through integrity verification.

Maintain an auditable disaster recovery history.

Demonstrate database restoration and failover.

✨ Key Features

1. Zero-Trust Access Control

Role-Based Access Control (RBAC)

Two-Factor Authentication

SQL Server Least Privilege

Two-person approval for sensitive DR operations

2. Secure Backup and Vault

Full database backups

Transaction log backups

Encrypted backup storage

SHA-256 integrity verification

Backup vault protection

3. Cyberattack Simulation

Ransomware simulation

Insider threat simulation

SQL Injection demonstration

DDoS/load simulation

Backup file tampering detection

4. Disaster Recovery

Primary and Secondary SQL Server

Recovery point selection

Backup integrity verification

Database restoration

Failover workflow

RTO and RPO monitoring

5. Audit and Blockchain

SQL Server Ledger

DR Blockchain

Cryptographic hash verification

Security event monitoring

Audit trail

🛠️ Technology Stack

Technology

Purpose

Python

Backend development

Streamlit

User interface

Microsoft SQL Server

Database management

Docker

Containerization

SQL

Database operations

AES-256

Backup encryption

SHA-256

Integrity verification

Git & GitHub

Version control

🏗️ Project Architecture

The platform connects two SQL Server nodes with a secure backup vault, application layer, audit system and disaster recovery workflow.

Primary SQL Server → Encrypted Backup Vault → Integrity Verification → Secondary SQL Server → Disaster Recovery

🚀 Installation and Setup

Clone this repository.

Install Python dependencies.

Configure your local environment variables.

Start Docker containers.

Initialize the database.

Launch the Streamlit application.

For complete instructions, refer to:

SETUP_GUIDE.md

USER_GUIDE.md

TROUBLESHOOTING.md

🔐 Demo Access

The project includes demonstration user accounts for different roles.

Refer to the demo credentials section in this documentation and follow the OTP instructions on the login screen.

⚠️ Security Disclaimer

This project is intended for educational and demonstration purposes in an isolated local environment.

Do not use real banking data.

Never upload actual passwords or private keys.

Run destructive attack simulations only against disposable demo databases.

Do not expose the demonstration environment publicly without a security review.

👩‍💻 Project Author

Anjali Sharma

MCA – Cyber Security

📚 Documentation

See the documentation files in this repository for installation, application usage and troubleshooting instructions.

⭐ Conclusion

ZeroTrustDR demonstrates how Zero-Trust security, encrypted backups, database integrity verification and disaster recovery can work together to improve database resilience against cyber threats.
