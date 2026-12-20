# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor
import re


def char_breakdown(text):
    upper = lower = digits = special = spaces = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, special, spaces


def mask_sensitive(text):
    """Mask emails (a***@domain.com) and 10-digit phone numbers (XXXXXX1234)."""
    def mask_email(m):
        user, domain = m.group(0).split("@")
        return user[0] + "*" * (len(user) - 1) + "@" + domain

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", mask_email, text)
    text = re.sub(r"\b\d{10}\b", lambda m: "X" * 6 + m.group(0)[-4:], text)
    return text


def password_report(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Has upper & lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Has a digit": any(c.isdigit() for c in pwd),
        "Has a symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = sum(rules.values())
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Medium", "Strong", "Very Strong"][score]
    print(f"  Strength score: {score}/5 ({label})")


def main():
    text = input("Enter a multi-word paragraph: ")
    pwd = input("Enter a candidate password: ")

    words = [w.strip(".,!?;:\"'()") for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

    print("\n========== TEXT REPORT ==========")
    print("Word count     :", len(words))
    print("Sentence count :", len(sentences))

    u, l, d, s, sp = char_breakdown(text)
    print(f"Uppercase: {u} | Lowercase: {l} | Digits: {d} | Special: {s} | Spaces: {sp}")

    palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print("Palindrome words:", palins if palins else "None")
    print("Reversed words  :", " ".join(w[::-1] for w in words))
    print("Masked preview  :", mask_sensitive(text))
    print("First 20 chars  :", text[:20], "| Last 10 chars:", text[-10:])

    print("\n========== PASSWORD AUDIT ==========")
    password_report(pwd)


if __name__ == "__main__":
    main()
