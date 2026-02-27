# Syntecxhub Secure Encrypted Chat

A secure multi-client TCP chat system built using modern cryptographic principles.

## 🔐 Security Architecture

This project implements:

- AES-256 (CBC Mode) encryption
- HMAC-SHA256 integrity verification
- PBKDF2 key derivation
- Timestamp-based replay protection
- Duplicate packet replay detection
- Multi-threaded server architecture
- Structured security logging

---

## 🚀 Features

- End-to-end encrypted messaging
- Integrity verification (tamper detection)
- Replay attack prevention (expiration + duplicate detection)
- Multi-client support
- Thread-based concurrency
- Centralized security logging

---

## 📦 Installation

1. Clone the repository
2. Install dependencies:


pip install -r requirements.txt


---

## ▶️ Run Instructions

Start the server:


python server.py


Start multiple clients:


python client.py


---

## 🛡 Replay Protection Mechanism

The system prevents replay attacks using:

- Timestamp validation (30-second validity window)
- Duplicate packet detection (timestamp tracking)
- HMAC integrity validation

If a packet is reused or expired, the server raises:


Replay attack detected!


---

## 📁 Log File

All security events are recorded in:


secure_chat.log


Includes:
- New connections
- Messages
- Security alerts
- Integrity failures
- Replay attempts

---

## ⚠ Disclaimer

This project is built for educational and defensive cybersecurity purposes.

That now looks professional.