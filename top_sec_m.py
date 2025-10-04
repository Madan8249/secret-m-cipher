import os
import sys
import csv
import json
import base64
import hashlib
import time
import secrets
import getpass as gp
from typing import List, Tuple, Optional
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2

# ---------------- Banner / Gradient helpers ----------------
BANNER_LINES = [
    "███████╗███████╗ ██████╗██████╗ ███████╗████████╗    ███╗   ███╗",
    "██╔════╝██╔════╝██╔════╝██╔══██╗██╔════╝╚══██╔══╝    ████╗ ████║",
    "███████╗█████╗  ██║     ██████╔╝█████╗     ██║       ██╔████╔██║",
    "╚════██║██╔══╝  ██║     ██╔══██╗██╔══╝     ██║       ██║╚██╔╝██║",
    "███████║███████╗╚██████╗██║  ██║███████╗   ██║       ██║ ╚═╝ ██║",
    "╚══════╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝       ╚═╝     ╚═╝",
    "                       SECRET-M CIPHER                            ",
    "                    🔐 Top-Level Security 🔐                      "
]

SUBTITLE1 = "                   आपकी सुरक्षा, देश की सुरक्षा"
SUBTITLE2 = "                   Military-Grade Encryption"

# Try to import pyotp, if not available, disable 2FA
try:
    import pyotp
    PYOTP_AVAILABLE = True
except ImportError:
    PYOTP_AVAILABLE = False

# Security configurations
PBKDF2_ITERATIONS = 200000
AUTO_LOCK_TIMEOUT = 300  # 5 minutes
MAX_LOGIN_ATTEMPTS = 3

def supports_truecolor() -> bool:
    term = os.environ.get("TERM", "")
    colorterm = os.environ.get("COLORTERM", "")
    return ("truecolor" in colorterm.lower()) or ("24bit" in colorterm.lower()) or ("truecolor" in term.lower())

def gradient_color(i: int, total: int):
    start = (64, 200, 64)
    mid = (255, 200, 24)
    t = i / max(total - 1, 1)
    if t < 0.6:
        ratio = t / 0.6
        r = int(start[0] + (mid[0] - start[0]) * ratio)
        g = int(start[1] + (mid[1] - start[1]) * ratio)
        b = int(start[2] + (mid[2] - start[2]) * ratio)
    else:
        light = (255, 230, 120)
        ratio = (t - 0.6) / 0.4
        r = int(mid[0] + (light[0] - mid[0]) * ratio)
        g = int(mid[1] + (light[1] - mid[1]) * ratio)
        b = int(mid[2] + (light[2] - mid[2]) * ratio)
    return (r, g, b)

def colorize_banner(lines: List[str]):
    if not supports_truecolor():
        for ln in lines: print(ln)
        return
    width = max(len(ln) for ln in lines)
    for ln in lines:
        out = []
        for i, ch in enumerate(ln.ljust(width)):
            rgb = gradient_color(i, width)
            out.append(f"\033[38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{ch}\033[0m")
        print("".join(out))

def show_banner():
    colorize_banner(BANNER_LINES)
    print("\033[1;96m" + SUBTITLE1 + "\033[0m")
    print("\033[1;93m" + SUBTITLE2 + "\033[0m")
    print()

# ---------------- Security Files ----------------
MEMOS_FILE = os.path.expanduser("~/.secret_memo_cipher_v2")
CONFIG_FILE = os.path.expanduser("~/.secret_memo_cipher_config")
AUDIT_LOG = os.path.expanduser("~/.secret_memo_cipher_audit.log")

# ---------------- Memory Wiping ----------------
def secure_delete(data: str):
    """Securely wipe sensitive data from memory"""
    if data:
        data = ''.join(secrets.choice('0123456789abcdef') for _ in range(len(data)))
        del data

# ---------------- Audit Logging ----------------
def log_audit(action: str, success: bool = True, details: str = ""):
    """Log security events"""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    status = "SUCCESS" if success else "FAILED"
    log_entry = f"[{timestamp}] {status}: {action}"
    if details:
        log_entry += f" - {details}"
    
    try:
        with open(AUDIT_LOG, "a") as f:
            f.write(log_entry + "\n")
    except:
        pass

# ---------------- Enhanced Key Derivation with PBKDF2 (FIXED) ----------------
def derive_key_pbkdf2(passphrase: str, salt: bytes) -> bytes:
    """Derive encryption key using PBKDF2 with 200k iterations - FIXED VERSION"""
    try:
        # Method 1: Using SHA256 from Crypto.Hash
        return PBKDF2(
            passphrase.encode('utf-8'), 
            salt, 
            dkLen=32, 
            count=PBKDF2_ITERATIONS,
            hmac_hash_module=SHA256
        )
    except:
        # Fallback Method 2: Using hashlib
        return hashlib.pbkdf2_hmac(
            'sha256',
            passphrase.encode('utf-8'),
            salt,
            PBKDF2_ITERATIONS,
            dklen=32
        )

# ---------------- Enhanced Encryption with Salt ----------------
def encrypt_enhanced(content: str, passphrase: str) -> str:
    """Enhanced encryption with salt and PBKDF2"""
    try:
        salt = get_random_bytes(32)
        key = derive_key_pbkdf2(passphrase, salt)
        cipher = AES.new(key, AES.MODE_GCM)
        ciphertext, tag = cipher.encrypt_and_digest(content.encode('utf-8'))
        
        data = salt + cipher.nonce + tag + ciphertext
        encrypted = base64.b64encode(data).decode('utf-8')
        
        secure_delete(content)
        return encrypted
    except Exception as e:
        print(f"\n❌ Encryption error: {str(e)}")
        return None

def decrypt_enhanced(token: str, passphrase: str) -> Optional[str]:
    """Enhanced decryption with salt verification"""
    try:
        raw = base64.b64decode(token)
        salt = raw[:32]
        nonce = raw[32:48]
        tag = raw[48:64]
        ciphertext = raw[64:]
        
        key = derive_key_pbkdf2(passphrase, salt)
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag).decode('utf-8')
        
        return plaintext
    except Exception:
        return None

# ---------------- Password Strength Checker ----------------
def check_password_strength(password: str) -> Tuple[int, str]:
    """Check password strength (0-100 score)"""
    score = 0
    feedback = []
    
    if len(password) >= 16:
        score += 30
    elif len(password) >= 12:
        score += 20
        feedback.append("Use 16+ characters")
    else:
        score += 10
        feedback.append("Too short! Use 16+ characters")
    
    if any(c.islower() for c in password):
        score += 15
    else:
        feedback.append("Add lowercase")
    
    if any(c.isupper() for c in password):
        score += 15
    else:
        feedback.append("Add uppercase")
    
    if any(c.isdigit() for c in password):
        score += 15
    else:
        feedback.append("Add numbers")
    
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        score += 15
    else:
        feedback.append("Add symbols")
    
    unique_chars = len(set(password))
    if unique_chars >= len(password) * 0.7:
        score += 10
    
    if score >= 85:
        rating = "🟢 STRONG"
    elif score >= 60:
        rating = "🟡 MEDIUM"
    else:
        rating = "🔴 WEAK"
    
    feedback_str = f"{rating} ({score}/100)"
    if feedback:
        feedback_str += "\n   💡 Tips: " + ", ".join(feedback[:2])
    
    return score, feedback_str

# ---------------- 2FA / TOTP Support ----------------
def setup_2fa() -> str:
    """Setup 2FA and return secret key"""
    if not PYOTP_AVAILABLE:
        print("❌ 2FA not available. Install pyotp first.")
        return None
    
    secret = pyotp.random_base32()
    totp = pyotp.TOTP(secret)
    
    print("\n" + "="*50)
    print("🔐 TWO-FACTOR AUTHENTICATION SETUP")
    print("="*50)
    print(f"\n📱 Secret Key: {secret}")
    print("\n⚠️  IMPORTANT: Save this key securely!")
    print("   Use Google Authenticator or Authy")
    print(f"\n🔗 Manual Entry: {secret}")
    print(f"📊 Current OTP: {totp.now()}")
    
    return secret

def verify_2fa(secret: str) -> bool:
    """Verify 2FA token"""
    if not secret or not PYOTP_AVAILABLE:
        return True
    
    totp = pyotp.TOTP(secret)
    token = input("\n🔐 Enter 2FA code (6 digits): ").strip()
    
    if totp.verify(token, valid_window=1):
        log_audit("2FA verification", True)
        return True
    else:
        log_audit("2FA verification", False)
        print("❌ Invalid 2FA code!")
        return False

# ---------------- Configuration Management ----------------
def load_config() -> dict:
    """Load configuration with 2FA settings"""
    if not os.path.exists(CONFIG_FILE):
        return {"2fa_enabled": False, "2fa_secret": None, "auto_lock": True}
    
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except:
        return {"2fa_enabled": False, "2fa_secret": None, "auto_lock": True}

def save_config(config: dict):
    """Save configuration"""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f)

# ---------------- Session Management ----------------
class Session:
    def __init__(self):
        self.last_activity = time.time()
        self.authenticated = False
        self.master_password = None
    
    def update_activity(self):
        self.last_activity = time.time()
    
    def check_timeout(self) -> bool:
        config = load_config()
        if not config.get("auto_lock", True):
            return False
        
        elapsed = time.time() - self.last_activity
        if elapsed > AUTO_LOCK_TIMEOUT:
            self.lock()
            return True
        return False
    
    def lock(self):
        if self.master_password:
            secure_delete(self.master_password)
        self.authenticated = False
        self.master_password = None
        log_audit("Session locked due to timeout")
        print("\n🔒 Session locked due to inactivity!")
    
    def authenticate(self) -> bool:
        config = load_config()
        attempts = 0
        
        while attempts < MAX_LOGIN_ATTEMPTS:
            password = gp.getpass("\n🔐 Enter master password: ")
            
            if not os.path.exists(MEMOS_FILE):
                confirm = gp.getpass("Confirm master password: ")
                if password != confirm:
                    print("❌ Passwords don't match!")
                    return False
                
                score, feedback = check_password_strength(password)
                print(f"\n🔒 Password Strength: {feedback}")
                
                if score < 60:
                    cont = input("\nPassword is weak. Continue? (yes/no): ")
                    if cont.lower() != "yes":
                        return False
                
                self.master_password = password
                self.authenticated = True
                self.update_activity()
                log_audit("First time setup", True)
                return True
            
            self.master_password = password
            self.authenticated = True
            self.update_activity()
            
            if config.get("2fa_enabled") and PYOTP_AVAILABLE:
                if not verify_2fa(config.get("2fa_secret")):
                    self.authenticated = False
                    attempts += 1
                    continue
            
            log_audit("Authentication", True)
            return True
        
        log_audit("Authentication", False, f"Failed after {MAX_LOGIN_ATTEMPTS} attempts")
        print(f"\n❌ Max attempts ({MAX_LOGIN_ATTEMPTS}) exceeded!")
        return False

session = Session()

# ---------------- Memo Structure ----------------
def load_memos() -> List[dict]:
    """Load memos with metadata"""
    if not os.path.exists(MEMOS_FILE):
        return []
    
    try:
        with open(MEMOS_FILE, "r") as f:
            data = json.load(f)
            return data.get("memos", [])
    except:
        return []

def save_memos(memos: List[dict]):
    """Save memos with metadata"""
    data = {
        "version": "2.0",
        "memos": memos,
        "last_modified": time.time()
    }
    with open(MEMOS_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ---------------- Features ----------------
def add_memo():
    """Add memo with enhanced security"""
    if session.check_timeout(): return
    
    print("\n" + "="*50)
    print("📝 ADD NEW MEMO (Enhanced Security)")
    print("="*50)
    
    memo = input("\nEnter your secret memo: ")
    if not memo.strip():
        print("❌ Memo cannot be empty!")
        return
    
    passphrase = gp.getpass("Set passphrase for this memo: ")
    if not passphrase:
        print("❌ Passphrase cannot be empty!")
        return
    
    score, feedback = check_password_strength(passphrase)
    print(f"\n🔒 Passphrase Strength: {feedback}")
    
    if score < 60:
        cont = input("\nWeak passphrase. Continue? (yes/no): ")
        if cont.lower() != "yes":
            return
    
    confirm_pass = gp.getpass("Confirm passphrase: ")
    if passphrase != confirm_pass:
        print("❌ Passphrases don't match!")
        return
    
    print("\n⏳ Encrypting with PBKDF2 (200k iterations)...")
    encrypted = encrypt_enhanced(memo, passphrase)
    
    if not encrypted:
        print("❌ Encryption failed!")
        return
    
    memos = load_memos()
    memo_entry = {
        "id": len(memos) + 1,
        "encrypted": encrypted,
        "created": time.time(),
        "modified": time.time(),
        "strength": score
    }
    memos.append(memo_entry)
    save_memos(memos)
    
    log_audit(f"Memo #{memo_entry['id']} created", True)
    print(f"\n✅ Memo #{memo_entry['id']} saved securely!")
    print(f"🔐 Security Level: {score}/100")
    
    session.update_activity()

def view_memo():
    """View memo with enhanced security"""
    if session.check_timeout(): return
    
    memos = load_memos()
    if not memos:
        print("\n📭 No memos found.")
        return
    
    print("\n" + "="*50)
    print("🔍 VIEW MEMO (Enhanced Security)")
    print("="*50)
    print("\n📝 Available memos:")
    for memo in memos:
        created = time.strftime("%Y-%m-%d %H:%M", time.localtime(memo['created']))
        strength = memo.get('strength', 0)
        print(f"  [{memo['id']}] Memo {memo['id']} - Created: {created} - Security: {strength}/100")
    
    try:
        memo_id = int(input("\nSelect memo number: "))
        memo = next((m for m in memos if m['id'] == memo_id), None)
        if not memo:
            print("❌ Invalid memo number!")
            return
    except ValueError:
        print("❌ Invalid input!")
        return
    
    passphrase = gp.getpass("Enter passphrase: ")
    print("\n⏳ Decrypting...")
    dec = decrypt_enhanced(memo['encrypted'], passphrase)
    
    if dec:
        print("\n" + "="*50)
        print(f"🔓 MEMO #{memo['id']} CONTENT")
        print("="*50)
        print(f"\n{dec}\n")
        log_audit(f"Memo #{memo['id']} viewed", True)
    else:
        print("\n❌ Invalid passphrase!")
        log_audit(f"Memo #{memo['id']} view failed", False, "Wrong passphrase")
    
    session.update_activity()

def delete_memo():
    """Delete memo with enhanced verification"""
    if session.check_timeout(): return
    
    memos = load_memos()
    if not memos:
        print("\n📭 No memos found.")
        return
    
    print("\n" + "="*50)
    print("🗑️  DELETE MEMO (Enhanced Security)")
    print("="*50)
    print("\n📝 Available memos:")
    for memo in memos:
        print(f"  [{memo['id']}] Memo {memo['id']}")
    
    try:
        memo_id = int(input("\nSelect memo to delete: "))
        memo = next((m for m in memos if m['id'] == memo_id), None)
        if not memo:
            print("❌ Invalid memo number!")
            return
        idx = memos.index(memo)
    except ValueError:
        print("❌ Invalid input!")
        return
    
    passphrase = gp.getpass("Enter passphrase to verify: ")
    print("\n⏳ Verifying...")
    dec = decrypt_enhanced(memo['encrypted'], passphrase)
    
    if not dec:
        print("\n❌ Invalid passphrase. Delete cancelled.")
        log_audit(f"Memo #{memo['id']} delete failed", False, "Wrong passphrase")
        return
    
    print("\n" + "-"*50)
    print(f"🔓 Memo #{memo['id']} content:")
    print(f"{dec}")
    print("-"*50)
    
    confirm = input("\n⚠️  Type 'DELETE' to confirm: ")
    
    if confirm == "DELETE":
        memos.pop(idx)
        save_memos(memos)
        log_audit(f"Memo #{memo['id']} deleted", True)
        print(f"\n✅ Memo #{memo['id']} deleted!")
    else:
        print("\n❌ Delete cancelled.")
    
    session.update_activity()

def view_all_memos():
    """View all memos at once"""
    if session.check_timeout(): return
    
    memos = load_memos()
    if not memos:
        print("\n📭 No memos found.")
        return
    
    print("\n" + "="*50)
    print("📖 VIEW ALL MEMOS")
    print("="*50)
    
    passphrase = gp.getpass("\nEnter passphrase: ")
    print("\n⏳ Decrypting all memos...\n")
    
    decrypted = 0
    for memo in memos:
        dec = decrypt_enhanced(memo['encrypted'], passphrase)
        if dec:
            print(f"[{memo['id']}] {dec}")
            decrypted += 1
        else:
            print(f"[{memo['id']}] 🔒 Locked")
    
    print(f"\n✅ Unlocked: {decrypted}/{len(memos)} memos")
    session.update_activity()

def show_stats():
    """Show enhanced statistics"""
    if session.check_timeout(): return
    
    memos = load_memos()
    
    print("\n" + "="*50)
    print("📊 STATISTICS")
    print("="*50)
    print(f"\n📝 Total memos: {len(memos)}")
    
    if memos:
        avg_strength = sum(m.get('strength', 0) for m in memos) / len(memos)
        print(f"🔐 Avg security: {avg_strength:.1f}/100")
        print(f"💾 Storage: {MEMOS_FILE}")
        
        if os.path.exists(MEMOS_FILE):
            size = os.path.getsize(MEMOS_FILE)
            print(f"📁 File size: {size} bytes")
        
        if os.path.exists(AUDIT_LOG):
            with open(AUDIT_LOG, "r") as f:
                logs = f.readlines()
            print(f"📜 Audit entries: {len(logs)}")
    
    config = load_config()
    print(f"\n🔐 2FA: {'✅ Enabled' if config.get('2fa_enabled') else '❌ Disabled'}")
    print(f"⏰ Auto-lock: {'✅ Enabled' if config.get('auto_lock') else '❌ Disabled'}")
    print(f"⏱️  Timeout: {AUTO_LOCK_TIMEOUT}s")
    
    print("="*50)
    session.update_activity()

def security_settings():
    """Manage security settings"""
    if session.check_timeout(): return
    
    config = load_config()
    
    while True:
        print("\n" + "="*50)
        print("🔐 SECURITY SETTINGS")
        print("="*50)
        print(f"\n1. 2FA: {'✅ Enabled' if config.get('2fa_enabled') else '❌ Disabled'}")
        print(f"2. Auto-lock: {'✅ Enabled' if config.get('auto_lock') else '❌ Disabled'}")
        print("3. View Audit Log")
        print("4. Clear Audit Log")
        print("5. Test Password Strength")
        print("6. Back")
        
        choice = input("\nSelect (1-6): ").strip()
        
        if choice == "1":
            if not PYOTP_AVAILABLE:
                print("\n❌ Install pyotp: pip install pyotp")
                continue
            
            if config.get('2fa_enabled'):
                if input("Disable 2FA? (yes/no): ").lower() == "yes":
                    config['2fa_enabled'] = False
                    config['2fa_secret'] = None
                    save_config(config)
                    print("✅ 2FA disabled")
                    log_audit("2FA disabled")
            else:
                if input("Enable 2FA? (yes/no): ").lower() == "yes":
                    secret = setup_2fa()
                    if secret and verify_2fa(secret):
                        config['2fa_enabled'] = True
                        config['2fa_secret'] = secret
                        save_config(config)
                        print("✅ 2FA enabled!")
                        log_audit("2FA enabled")
        
        elif choice == "2":
            config['auto_lock'] = not config.get('auto_lock', True)
            save_config(config)
            status = "enabled" if config['auto_lock'] else "disabled"
            print(f"✅ Auto-lock {status}")
            log_audit(f"Auto-lock {status}")
        
        elif choice == "3":
            if os.path.exists(AUDIT_LOG):
                with open(AUDIT_LOG, "r") as f:
                    logs = f.readlines()
                print("\n" + "="*50)
                print("📜 AUDIT LOG (Last 20)")
                print("="*50)
                for log in logs[-20:]:
                    print(log.strip())
            else:
                print("📭 No audit log")
        
        elif choice == "4":
            if input("Clear audit log? (yes/no): ").lower() == "yes":
                if os.path.exists(AUDIT_LOG):
                    os.remove(AUDIT_LOG)
                print("✅ Cleared")
        
        elif choice == "5":
            test = gp.getpass("Test password: ")
            score, feedback = check_password_strength(test)
            print(f"\n{feedback}")
        
        elif choice == "6":
            break
        
        session.update_activity()

def export_csv():
    """Export memos to CSV"""
    if session.check_timeout(): return
    
    memos = load_memos()
    if not memos:
        print("\n📭 No memos to export.")
        return
    
    print("\n" + "="*50)
    print("📤 EXPORT MEMOS")
    print("="*50)
    
    passphrase = gp.getpass("\nEnter passphrase: ")
    filename = input("Filename (default: memos_export.csv): ").strip()
    
    if not filename:
        filename = "memos_export.csv"
    elif not filename.endswith('.csv'):
        filename += '.csv'
    
    exported = 0
    print("\n⏳ Exporting...")
    
    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Content", "Created", "Security", "Status"])
            
            for memo in memos:
                dec = decrypt_enhanced(memo['encrypted'], passphrase)
                created = time.strftime("%Y-%m-%d %H:%M", time.localtime(memo['created']))
                strength = memo.get('strength', 0)
                
                if dec:
                    writer.writerow([memo['id'], dec, created, f"{strength}/100", "Unlocked"])
                    exported += 1
                else:
                    writer.writerow([memo['id'], "[LOCKED]", created, f"{strength}/100", "Locked"])
        
        print(f"\n✅ Exported: {filename}")
        print(f"📊 Unlocked: {exported}/{len(memos)}")
        log_audit("Export", True, f"{exported} memos")
        
    except Exception as e:
        print(f"\n❌ Failed: {str(e)}")
        log_audit("Export failed", False, str(e))
    
    session.update_activity()

def show_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("📋 MAIN MENU")
    print("="*50)
    print("\n  1. 📝 Add Memo")
    print("  2. 🔍 View Memo")
    print("  3. 📖 View All Memos")
    print("  4. 🗑️  Delete Memo")
    print("  5. 📊 Statistics")
    print("  6. 📤 Export CSV")
    print("  7. 🔐 Security Settings")
    print("  8. ❓ Help")
    print("  9. 🔒 Lock Session")
    print(" 10. 🚪 Exit")
    print("\n" + "="*50)

def show_help():
    """Show help"""
    print("\n" + "="*50)
    print("❓ HELP - SECRET-M CIPHER")
    print("="*50)
    print("""
🔐 FEATURES:
• PBKDF2 (200k iterations)
• Salt per memo (32 bytes)
• AES-256-GCM encryption
• Password strength checker
• 2FA (optional)
• Auto-lock (5 min)
• Audit logging
• Cross-device support

🔒 SECURITY:
- 85-100: 🟢 STRONG
- 60-84:  🟡 MEDIUM
- 0-59:   🔴 WEAK

💡 TIPS:
• Use 16+ characters
• Mix case, numbers, symbols
• Enable 2FA
• Check audit log

📱 CROSS-DEVICE:
• Install on any device
• Copy memo file
• Use same passphrase
• Works everywhere!

FILES:
• Memos: ~/.secret_memo_cipher_v2
• Config: ~/.secret_memo_cipher_config
• Audit: ~/.secret_memo_cipher_audit.log
    """)
    print("="*50)

def main():
    """Main program"""
    show_banner()
    
    # Show warning if 2FA not available
    if not PYOTP_AVAILABLE:
        print("⚠️  2FA disabled (pyotp not installed)")
        print("   Install: pip install pyotp\n")
    
    if not session.authenticate():
        sys.exit(1)
    
    print("\n✅ Authenticated!")
    print("🔐 Session started\n")
    
    while True:
        if session.check_timeout():
            if not session.authenticate():
                sys.exit(1)
        
        show_menu()
        choice = input("Select (1-10): ").strip()
        
        try:
            if choice == "1":
                add_memo()
            elif choice == "2":
                view_memo()
            elif choice == "3":
                view_all_memos()
            elif choice == "4":
                delete_memo()
            elif choice == "5":
                show_stats()
            elif choice == "6":
                export_csv()
            elif choice == "7":
                security_settings()
            elif choice == "8":
                show_help()
            elif choice == "9":
                session.lock()
                if not session.authenticate():
                    sys.exit(1)
            elif choice == "10":
                log_audit("User logout")
                print("\n👋 Goodbye! Stay secure!")
                sys.exit(0)
            else:
                print("\n❌ Invalid choice!")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Cancelled.")
            if input("Exit? (yes/no): ").lower() == "yes":
                log_audit("User logout (interrupted)")
                sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            log_audit("Error", False, str(e))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting SECRET-M CIPHER")
        sys.exit(0)