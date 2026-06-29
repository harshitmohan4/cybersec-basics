"""
password_strength_checker.py
-----------------------------
Simple Password Strength Checker
Week 1 – Task 4 | Cybersecurity Internship

Evaluates password strength based on:
  - Length
  - Uppercase letters
  - Lowercase letters
  - Digits
  - Special characters
  - Common password detection
  - Repeated character detection

Author: Harshit | June 2025
"""

import re
import getpass
import string

# ── Common weak passwords list ────────────────────────
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "admin", "letmein", "welcome", "monkey",
    "1234567890", "iloveyou", "sunshine", "princess",
    "dragon", "master", "hello", "freedom", "passw0rd",
    "password123", "admin123", "qwerty123", "test123",
}

# ── Strength levels ───────────────────────────────────
LEVELS = {
    (0, 20):  ("Very Weak",  "🔴", "This password would be cracked instantly."),
    (20, 40): ("Weak",       "🟠", "Very easy to crack. Do not use this."),
    (40, 60): ("Fair",       "🟡", "Crackable with moderate effort. Needs improvement."),
    (60, 80): ("Strong",     "🟢", "Good password. Could be stronger with more length."),
    (80, 101):("Very Strong","💪", "Excellent password! Hard to crack."),
}


def get_strength_label(score: int):
    for (low, high), (label, icon, msg) in LEVELS.items():
        if low <= score < high:
            return label, icon, msg
    return "Very Strong", "💪", "Excellent!"


def check_password(password: str) -> dict:
    """Analyse password and return detailed results."""
    results = {}

    # ── Checks ────────────────────────────────────────
    results["length"]        = len(password)
    results["has_upper"]     = bool(re.search(r"[A-Z]", password))
    results["has_lower"]     = bool(re.search(r"[a-z]", password))
    results["has_digit"]     = bool(re.search(r"\d", password))
    results["has_special"]   = bool(re.search(r"[!@#$%^&*()\-_=+{};:,<.>/?\\|`~\[\]'\"]", password))
    results["is_common"]     = password.lower() in COMMON_PASSWORDS
    results["has_repeats"]   = bool(re.search(r"(.)\1{2,}", password))  # 3+ same chars in a row
    results["has_space"]     = " " in password

    # ── Scoring ───────────────────────────────────────
    score = 0

    # Length scoring (up to 40 points)
    l = results["length"]
    if l >= 20:   score += 40
    elif l >= 16: score += 35
    elif l >= 12: score += 28
    elif l >= 10: score += 20
    elif l >= 8:  score += 12
    elif l >= 6:  score += 6
    else:         score += 0

    # Character variety (up to 40 points)
    if results["has_upper"]:   score += 10
    if results["has_lower"]:   score += 10
    if results["has_digit"]:   score += 10
    if results["has_special"]: score += 10

    # Bonus: passphrase with spaces (up to 10 pts)
    if results["has_space"] and l >= 20:
        score += 10
    elif results["has_space"]:
        score += 5

    # Penalties
    if results["is_common"]:   score = min(score, 10)   # cap at 10 if common
    if results["has_repeats"]: score = max(0, score - 15)

    score = min(score, 100)
    results["score"] = score

    label, icon, msg = get_strength_label(score)
    results["label"] = label
    results["icon"]  = icon
    results["msg"]   = msg

    # ── Suggestions ───────────────────────────────────
    tips = []
    if l < 12:
        tips.append("Use at least 12 characters (16+ recommended)")
    if not results["has_upper"]:
        tips.append("Add uppercase letters (A-Z)")
    if not results["has_lower"]:
        tips.append("Add lowercase letters (a-z)")
    if not results["has_digit"]:
        tips.append("Add numbers (0-9)")
    if not results["has_special"]:
        tips.append("Add special characters (!@#$%^&*)")
    if results["is_common"]:
        tips.append("This is a well-known common password — never use it!")
    if results["has_repeats"]:
        tips.append("Avoid repeating the same character 3+ times in a row")
    if not tips:
        tips.append("Great password! Store it in a password manager.")

    results["tips"] = tips
    return results


def draw_bar(score: int, width: int = 30) -> str:
    """Draw a visual progress bar for score."""
    filled = int(score / 100 * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {score}/100"


def estimate_crack_time(score: int) -> str:
    if score >= 80: return "Millions of years (with current hardware)"
    if score >= 60: return "Several years"
    if score >= 40: return "Days to weeks"
    if score >= 20: return "Minutes to hours"
    return "Instantly (< 1 second)"


def print_result(r: dict):
    print("\n" + "=" * 54)
    print(f"  PASSWORD STRENGTH ANALYSIS")
    print("=" * 54)

    print(f"\n  Strength : {r['icon']}  {r['label']}")
    print(f"  Score    : {draw_bar(r['score'])}")
    print(f"  Verdict  : {r['msg']}")
    print(f"  Est. crack time: {estimate_crack_time(r['score'])}")

    print("\n  ── CHECKS ──────────────────────────────────")
    checks = [
        ("Length",          f"{r['length']} characters", r["length"] >= 12),
        ("Uppercase",       "Present" if r["has_upper"]   else "Missing", r["has_upper"]),
        ("Lowercase",       "Present" if r["has_lower"]   else "Missing", r["has_lower"]),
        ("Numbers",         "Present" if r["has_digit"]   else "Missing", r["has_digit"]),
        ("Special chars",   "Present" if r["has_special"] else "Missing", r["has_special"]),
        ("Common password", "YES ⚠️"  if r["is_common"]   else "No",     not r["is_common"]),
        ("Repeated chars",  "YES ⚠️"  if r["has_repeats"] else "No",     not r["has_repeats"]),
    ]
    for label, value, ok in checks:
        icon = "✅" if ok else "❌"
        print(f"  {icon}  {label:<18} {value}")

    print("\n  ── SUGGESTIONS ─────────────────────────────")
    for tip in r["tips"]:
        print(f"  💡  {tip}")

    print("\n  ── EXAMPLE STRONG PASSWORDS ────────────────")
    print("  ✅  Mountain$Lake#9River!")
    print("  ✅  kJ#8mPq!xL2@vN5w")
    print("  ✅  Correct-Horse-Battery-Staple!42")
    print("\n  💡  Tip: Use a password manager to generate & store these.")
    print("=" * 54 + "\n")


def run():
    print("\n" + "=" * 54)
    print("  🔐 PASSWORD STRENGTH CHECKER")
    print("  Week 1 – Task 4 | Cybersecurity Internship")
    print("=" * 54)

    while True:
        print("\nOptions:")
        print("  1 – Check a password (hidden input)")
        print("  2 – Check a password (visible input)")
        print("  3 – Run demo with sample passwords")
        print("  4 – Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            pwd = getpass.getpass("\n  Enter password to check: ")
            if pwd:
                print_result(check_password(pwd))
            else:
                print("  ⚠️  No password entered.")

        elif choice == "2":
            pwd = input("\n  Enter password to check: ").strip()
            if pwd:
                print_result(check_password(pwd))
            else:
                print("  ⚠️  No password entered.")

        elif choice == "3":
            demos = [
                ("123456",              "Very common, very short"),
                ("password123",         "Classic weak password"),
                ("John1990",            "Name + year pattern"),
                ("Tr0ub4dor&3",         "Fair — mixed but known pattern"),
                ("kJ#8mPq!xL2@vN5w",   "Strong random password"),
                ("Correct-Horse-Battery-Staple!42", "Strong passphrase"),
            ]
            print("\n  ── DEMO: Sample Passwords ───────────────────")
            for pwd, label in demos:
                r = check_password(pwd)
                masked = pwd[:2] + "*" * (len(pwd) - 4) + pwd[-2:] if len(pwd) > 4 else "****"
                print(f"\n  Test: {label}")
                print(f"  Password: {masked}")
                print(f"  Score: {r['score']}/100  |  {r['icon']} {r['label']}")
                print(f"  Crack time: {estimate_crack_time(r['score'])}")

        elif choice == "4":
            print("\n  Stay secure! 🔐\n")
            break
        else:
            print("  Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    run()
