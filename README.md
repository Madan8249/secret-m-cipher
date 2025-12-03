# 🔐 SECRET-M CIPHER

**Military-Grade Encrypted Memo Manager | आपकी सुरक्षा, देश की सुरक्षा**

A professional, cross-platform CLI tool for managing encrypted memos with top-level security features including PBKDF2 key derivation, AES-256-GCM encryption, Two-Factor Authentication, auto-lock, and comprehensive audit logging.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Encryption](https://img.shields.io/badge/encryption-AES--256--GCM-red)
![Security](https://img.shields.io/badge/security-military--grade-orange)
![Cross Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

```
███████╗███████╗ ██████╗██████╗ ███████╗████████╗    ███╗   ███╗
██╔════╝██╔════╝██╔════╝██╔══██╗██╔════╝╚══██╔══╝    ████╗ ████║
███████╗█████╗  ██║     ██████╔╝█████╗     ██║       ██╔████╔██║
╚════██║██╔══╝  ██║     ██╔══██╗██╔══╝     ██║       ██║╚██╔╝██║
███████║███████╗╚██████╗██║  ██║███████╗   ██║       ██║ ╚═╝ ██║
╚══════╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝       ╚═╝     ╚═╝
                       SECRET-M CIPHER
                    🔐 Top-Level Security 🔐
```

## 🌟 Why SECRET-M CIPHER?

- 🔒 **Military-Grade Security** - PBKDF2 with 200,000 iterations
- 🌍 **100% Cross-Platform** - Works on Windows, Linux, macOS, Termux
- 📱 **Portable Encryption** - Access your memos on any device
- 🇮🇳 **Made in India** - आपकी सुरक्षा, देश की सुरक्षा
- 🚫 **Zero Cloud Dependency** - Your data stays with you
- 🎨 **Beautiful Terminal UI** - Gradient colors and intuitive interface

## ✨ Key Features

### 🔐 Advanced Security

| Feature | Description |
|---------|-------------|
| **PBKDF2 Key Derivation** | 200,000 iterations - Extreme protection against brute-force |
| **AES-256-GCM** | Military-grade authenticated encryption |
| **Unique Salt per Memo** | 32-byte salt prevents rainbow table attacks |
| **Password Strength Meter** | Real-time feedback on passphrase quality |
| **Two-Factor Authentication** | Optional TOTP support (Google Authenticator) |
| **Auto-Lock** | Session timeout after 5 minutes of inactivity |
| **Audit Logging** | Complete security event tracking |
| **Memory Wiping** | Secure deletion of sensitive data from RAM |

### 💪 Core Capabilities

- ✅ Add encrypted memos with individual passphrases
- ✅ View single or all memos at once
- ✅ Delete memos with passphrase verification
- ✅ Export memos to CSV format
- ✅ Real-time statistics and monitoring
- ✅ Comprehensive security settings
- ✅ Cross-device memo access
- ✅ Fallback encryption methods

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.7 or higher
python --version

# pip (Python package installer)
pip --version
```

### Installation

#### Option 1: Quick Install (Recommended)

```bash
# Clone the repository
git clone git@github.com:soren-code/secret-m-cipher.git
cd secret-m-cipher

# Install dependencies
pip install -r requirements.txt

# Run
python top_sec_m.py
```

#### Option 2: Termux (Android)

```bash
# Update packages
pkg update && pkg upgrade

# Install Python
pkg install python

# Clone and setup
git clone https://github.com/soren-code/secret-m-cipher.git
cd secret-m-cipher
pip install pycryptodome

# Run
python top_sec_m.py
```

#### Option 3: Manual Setup

```bash
# Install only required package
pip install pycryptodome

# Optional: Install 2FA support
pip install pyotp

# Download script
wget https://github.com/soren-code/secret-m-cipher.git

# Run
python top_sec_m.py
```

### First Run

```bash
$ python top_sec_m.py

# You'll be prompted to:
1. Set master password (use 16+ characters)
2. Optionally enable Two-Factor Authentication

🔐 Enter master password: ****************
Confirm master password: ****************

🔒 Password Strength: 🟢 STRONG (92/100)
✅ Authenticated!
🔐 Session started
```

## 📖 Usage Guide

### Basic Workflow

```bash
# 1. Add a memo
Select (1-10): 1
Enter your secret memo: My confidential API key: sk_live_abc123
Set passphrase for this memo: ****************
Confirm passphrase: ****************

⏳ Encrypting with PBKDF2 (200k iterations)...
✅ Memo #1 saved securely!
🔐 Security Level: 88/100

# 2. View a memo
Select (1-10): 2
Select memo number: 1
Enter passphrase: ****************

⏳ Decrypting...
🔓 MEMO #1 CONTENT
My confidential API key: sk_live_abc123

# 3. View all memos
Select (1-10): 3
Enter passphrase: ****************

⏳ Decrypting all memos...
[1] My confidential API key: sk_live_abc123
[2] Another secret memo

✅ Unlocked: 2/2 memos
```

### Main Menu Options

```
📋 MAIN MENU
==================================================

  1. 📝 Add Memo           - Create new encrypted memo
  2. 🔍 View Memo          - View specific memo
  3. 📖 View All Memos     - Decrypt all at once
  4. 🗑️  Delete Memo        - Remove memo securely
  5. 📊 Statistics         - View stats and info
  6. 📤 Export CSV         - Export to CSV file
  7. 🔐 Security Settings  - Configure 2FA, auto-lock
  8. ❓ Help               - Show help information
  9. 🔒 Lock Session       - Manual session lock
 10. 🚪 Exit               - Exit application
```

## 🔒 Security Architecture

### Encryption Flow

```
Plain Text Memo
      ↓
User Passphrase + Random Salt (32 bytes)
      ↓
PBKDF2 (200,000 iterations, SHA-256)
      ↓
32-byte Encryption Key
      ↓
AES-256-GCM Encryption
      ↓
[Salt:32][Nonce:16][Tag:16][Ciphertext:Variable]
      ↓
Base64 Encoded Encrypted Memo
```

### Security Layers

1. **Layer 1: Master Password** - Application access control
2. **Layer 2: 2FA (Optional)** - Time-based one-time password
3. **Layer 3: Individual Passphrase** - Per-memo encryption
4. **Layer 4: PBKDF2** - 200,000 iterations key derivation
5. **Layer 5: Unique Salt** - 32 bytes per memo
6. **Layer 6: AES-256-GCM** - Authenticated encryption
7. **Layer 7: Auto-Lock** - Session timeout protection

### Data Structure

```json
{
  "version": "2.0",
  "memos": [
    {
      "id": 1,
      "encrypted": "base64_encoded_encrypted_data",
      "created": 1696435200.123,
      "modified": 1696435200.123,
      "strength": 88
    }
  ],
  "last_modified": 1696435200.123
}
```

## 🌍 Cross-Platform & Cross-Device Usage

### Supported Platforms

| Platform | Status | Notes |
|----------|--------|-------|
| 🪟 **Windows** | ✅ Full Support | Windows 7+ |
| 🐧 **Linux** | ✅ Full Support | All distributions |
| 🍎 **macOS** | ✅ Full Support | macOS 10.12+ |
| 📱 **Termux (Android)** | ✅ Full Support | Requires setup |
| 🐳 **Docker** | ✅ Compatible | Any platform |
| ☁️ **Cloud Servers** | ✅ Compatible | Ubuntu, Debian, etc. |

### Cross-Device Workflow

**Device 1 (Create Memos):**
```bash
# Create memos
python top_sec_m.py
# Add memos with strong passphrases

# Encrypted file location:
~/.secret_memo_cipher_v2
```

**Device 2 (Access Memos):**
```bash
# Method 1: Copy file directly
scp user@device1:~/.secret_memo_cipher_v2 ~/

# Method 2: Use cloud storage (file is encrypted!)
cp ~/.secret_memo_cipher_v2 ~/Dropbox/

# Method 3: USB drive
cp ~/.secret_memo_cipher_v2 /media/usb/

# Install SECRET-M CIPHER on Device 2
pip install pycryptodome
python top_sec_m.py

# Access memos with original passphrases
# Master password can be different!
```

### ☁️ Cloud Sync (Safe!)

Since memos are encrypted, you can safely sync via:
- ✅ Dropbox
- ✅ Google Drive
- ✅ OneDrive
- ✅ iCloud
- ✅ Any cloud service

```bash
# Example: Dropbox sync
cp ~/.secret_memo_cipher_v2 ~/Dropbox/SecretMemos/
```

## 📊 Password Strength Guide

| Score | Rating | Security Level | Recommendation |
|-------|--------|----------------|----------------|
| 85-100 | 🟢 STRONG | Very High | Excellent! Safe to use |
| 60-84 | 🟡 MEDIUM | Medium | Acceptable, but improve |
| 0-59 | 🔴 WEAK | Low | Not recommended |

### Examples

✅ **STRONG Passphrases:**
```
Correct-Horse-Battery-Staple-2025!
MyS3cur3P@ssw0rd!WithSymbols#2025
I<3SecretMemos&Security@India
भारत-की-सुरक्षा-2025@Cipher!
```

❌ **WEAK Passphrases:**
```
password123
12345678
qwerty
india2025
```

## 🔐 Two-Factor Authentication (2FA)

### Setup Guide

1. **Enable 2FA:**
```bash
Select (1-10): 7  # Security Settings
Select (1-6): 1   # 2FA Status
Enable 2FA? yes
```

2. **Save Secret Key:**
```
📱 Secret Key: JBSWY3DPEHPK3PXP

⚠️  IMPORTANT: Save this key securely!
```

3. **Add to Authenticator App:**
- Open Google Authenticator or Authy
- Tap "+" → "Enter a setup key"
- Account: SECRET-M CIPHER
- Key: JBSWY3DPEHPK3PXP
- Type: Time-based

4. **Verify:**
```
🔐 Enter 2FA code (6 digits): 123456
✅ 2FA enabled successfully!
```

### Supported Apps
- ✅ Google Authenticator
- ✅ Authy
- ✅ Microsoft Authenticator
- ✅ 1Password
- ✅ Bitwarden

## 📁 File Structure

```
secret-m-cipher/
├── top_sec_m.py       # Main application
├── README.md                # This file
├── LICENSE                  # MIT License
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── docs/                   # Documentation (optional)
    ├── SECURITY.md
    └── CONTRIBUTING.md
```

### Generated Files (Hidden)

```
~/.secret_memo_cipher_v2           # Encrypted memos database
~/.secret_memo_cipher_config       # Configuration (2FA, settings)
~/.secret_memo_cipher_audit.log    # Security audit log
```

## 🛠️ Configuration

### Change Auto-Lock Timeout

Edit `top_sec_m.py` (Line 37):
```python
AUTO_LOCK_TIMEOUT = 600  # 10 minutes (default: 300)
```

### Increase PBKDF2 Iterations

Edit `top_sec_m.py` (Line 36):
```python
PBKDF2_ITERATIONS = 500000  # More secure but slower (default: 200000)
```

### Disable Auto-Lock

Via Security Settings menu or edit config manually.

## 📊 Performance Benchmarks

| Operation | Time | CPU | Notes |
|-----------|------|-----|-------|
| Add Memo | ~150ms | Low | PBKDF2 + encryption |
| View Memo | ~150ms | Low | PBKDF2 + decryption |
| View All (10 memos) | ~1.5s | Medium | Parallel processing |
| Password Check | <1ms | Very Low | Client-side only |
| 2FA Verify | ~5ms | Very Low | TOTP validation |
| Export CSV | ~150ms per memo | Low | Sequential decryption |

*Tested on: Intel i5, 8GB RAM, SSD*

## 🆚 Comparison with Other Tools

| Feature | SECRET-M CIPHER | Standard Notes | KeePass | Plain Text |
|---------|----------------|----------------|---------|------------|
| **Encryption** | AES-256-GCM | AES-256 | AES-256 | None |
| **Key Derivation** | PBKDF2 (200k) | PBKDF2 (110k) | AES-KDF | None |
| **Salt per Entry** | ✅ Yes | ✅ Yes | ✅ Yes | ❌ No |
| **2FA Support** | ✅ Yes | ✅ Yes | ❌ No | ❌ No |
| **Cross-Platform** | ✅ Yes | ✅ Yes | ⚠️ Limited | ✅ Yes |
| **CLI Interface** | ✅ Yes | ❌ No | ❌ No | ✅ Yes |
| **No Cloud Required** | ✅ Yes | ❌ No | ✅ Yes | ✅ Yes |
| **Open Source** | ✅ Yes | ✅ Yes | ✅ Yes | N/A |
| **File Size** | ~15 KB | ~50 MB | ~2 MB | N/A |
| **Learning Curve** | Easy | Medium | Medium | N/A |

## 🐛 Troubleshooting

### Common Issues

#### 1. `ModuleNotFoundError: No module named 'Crypto'`

**Solution:**
```bash
pip uninstall pycrypto pycryptodome
pip install pycryptodome --upgrade
```

#### 2. `'builtin_function_or_method' object has no attribute 'digest_size'`

**Solution:** Already fixed in latest version. Update the code.

#### 3. 2FA Not Working

**Solution:**
```bash
# Install pyotp
pip install pyotp

# Check system time (must be accurate)
date
```

#### 4. Session Keeps Locking

**Solution:**
```bash
# Disable auto-lock via Security Settings
Select option: 7 → 2 → Disable
```

#### 5. Forgot Master Password

⚠️ **No Recovery Available**
- All memos remain encrypted
- Individual memo passphrases still work if you remember them
- Must delete `~/.secret_memo_cipher_v2` to start fresh

### Termux-Specific Issues

```bash
# If colors not working
export TERM=xterm-256color

# If file permissions error
chmod 600 ~/.secret_memo_cipher_v2

# If Python not found
pkg install python
```

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

### Areas for Contribution

- [ ] GUI version (Qt/Tkinter)
- [ ] Hardware key support (YubiKey)
- [ ] Biometric authentication
- [ ] Mobile app (Android/iOS)
- [ ] Browser extension
- [ ] Multi-language support
- [ ] Batch operations
- [ ] Note categories/tags
- [ ] Secure note sharing
- [ ] Cloud backup (encrypted)

## 📝 Requirements

### Minimum
```
Python 3.7+
pycryptodome>=3.19.0
```

### Recommended
```
Python 3.9+
pycryptodome>=3.19.0
pyotp>=2.9.0  # For 2FA support
```

## ⚠️ Security Disclaimer

SECRET-M CIPHER provides **strong encryption** for your memos, but:

### ✅ Protects Against:
- ✅ Unauthorized file access
- ✅ Data breaches
- ✅ Network attacks (no network used)
- ✅ Casual snooping
- ✅ Brute-force attacks (with strong passphrase)
- ✅ Rainbow table attacks

### ⚠️ Cannot Protect Against:
- ⚠️ Physical access to unlocked computer
- ⚠️ Malware/keyloggers on your system
- ⚠️ Weak passphrases
- ⚠️ Quantum computers (future threat)
- ⚠️ Advanced forensics (RAM dumps)
- ⚠️ Social engineering

### 🔒 Your Responsibility:
1. Use **strong passphrases** (16+ characters, mixed case, numbers, symbols)
2. Keep system **malware-free** (antivirus, updates)
3. Enable **full disk encryption** (BitLocker/FileVault/LUKS)
4. **Lock computer** when away
5. **Regular backups** of encrypted memos
6. Enable **2FA** for maximum security
7. **Secure physical access** to devices

**No encryption is 100% secure if the system is compromised.**

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ❌ Liability
- ❌ Warranty

## 🙏 Acknowledgments

- **PyCryptodome** - Excellent encryption library
- **PyOTP** - TOTP implementation
- **Python Community** - Amazing ecosystem
- **Security Researchers** - Best practices and standards
- **Open Source Community** - Inspiration and support

## 📞 Support & Contact

- 🐛 **Issues:** [GitHub Issues](https://github.com/soren-code/secret-m-cipher)
- 💬 **Discussions:** [GitHub Discussions](https://github.com/soren-code/secret-m-cipher)
- 📧 **Email:** mmsoren8061@gmail.com
- 🌐 **Website:** https://mywebsite.com

## 🌟 Star This Project
Found SECRET-M CIPHER useful? give it a star! ⭐

Your support helps the project grow and motivates further development.
[⭐ Star on GitHub](https://github.com/soren-code/secret-m-cipher)



## 🔄 Version History

### v2.0.0 (2025-10-04) - Enhanced Release
- ✅ PBKDF2 key derivation (200k iterations)
- ✅ Unique salt per memo (32 bytes)
- ✅ Password strength meter with real-time feedback
- ✅ Two-Factor Authentication (TOTP)
- ✅ Auto-lock feature (5 min timeout)
- ✅ Comprehensive audit logging
- ✅ Memory wiping for sensitive data
- ✅ Session management with timeout
- ✅ Enhanced metadata tracking
- ✅ Cross-device support
- ✅ Fallback encryption methods
- ✅ Beautiful gradient UI

### v1.0.0 (2025-10-03) - Initial Release
- Basic AES-256-GCM encryption
- CRUD operations for memos
- CSV export functionality

## 🎯 Roadmap

### Short Term (Q4 2025)
- [ ] GUI version release
- [ ] Multi-language support (Hindi, English, Spanish)
- [ ] Mobile app development
- [ ] Docker image

### Long Term (2026)
- [ ] Hardware key support
- [ ] Cloud backup with E2EE
- [ ] Note sharing feature
- [ ] Browser extension

## 📚 Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [Security Best Practices](docs/SECURITY.md)
- [API Documentation](docs/API.md)
- [Contributing Guidelines](docs/CONTRIBUTING.md)
- [FAQ](docs/FAQ.md)

## 💖 Support the Project

If you find SECRET-M CIPHER useful:
- ⭐ Star the repository
- 🐛 Report bugs
- 💡 Suggest features
- 🔀 Contribute code
- 📢 Share with others
- ☕ [Buy me a coffee](https://buymeacoffee.com/yourusername)

---

<div align="center">

**⚡ आपकी सुरक्षा, देश की सुरक्षा ⚡**

Made with 🔐, 🛡️, and ❤️ in India

[Report Bug](https://github.com/soren-code/secret-m-cipher) · [Request Feature](https://github.com/soren-code/secret-m-cipher) · [Documentation](https://github.com/soren-code/secret-m-cipher)

</div>
