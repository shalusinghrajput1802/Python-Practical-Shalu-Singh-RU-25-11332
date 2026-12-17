# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 1
# Question Number: 1.2

import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = re.findall(r"[.!?]+", paragraph)
sentence_count = len(sentences) if sentences else (1 if paragraph.strip() else 0)

print("\n----- TEXT ANALYSIS REPORT -----")
print("Word count:", len(words))
print("Sentence count:", sentence_count)

counts = {"uppercase": 0, "lowercase": 0, "digits": 0,
          "special symbols": 0, "spaces": 0}
for char in paragraph:
    if char.isupper():
        counts["uppercase"] += 1
    elif char.islower():
        counts["lowercase"] += 1
    elif char.isdigit():
        counts["digits"] += 1
    elif char.isspace():
        counts["spaces"] += 1
    else:
        counts["special symbols"] += 1

for label, count in counts.items():
    print(f"{label.title()}: {count}")

palindrome_words = []
for word in words:
    clean = "".join(ch for ch in word if ch.isalnum())
    if len(clean) > 1 and clean.casefold() == clean[::-1].casefold():
        palindrome_words.append(clean)
print("Palindrome words:", palindrome_words or "None")

print("Reversed words:", " ".join(word[::-1] for word in words))

def mask_email(match):
    address = match.group(0)
    local, domain = address.split("@", 1)
    visible = local[:2]
    return visible + "*" * max(3, len(local) - 2) + "@" + domain

masked = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                mask_email, paragraph)

def mask_phone(match):
    digits = re.sub(r"\D", "", match.group(0))
    return "*" * max(0, len(digits) - 4) + digits[-4:]

masked = re.sub(r"(?<!\d)\+?\d[\d\s-]{8,}\d(?!\d)", mask_phone, masked)
print("Masked preview:", masked)

rules = [
    ("Length at least 10", len(password) >= 10),
    ("Mixed uppercase and lowercase", any(c.isupper() for c in password)
     and any(c.islower() for c in password)),
    ("Contains a digit", any(c.isdigit() for c in password)),
    ("Contains a symbol", any(not c.isalnum() and not c.isspace() for c in password)),
    ("Contains no spaces", not any(c.isspace() for c in password)),
]
score = 0
print("\n----- PASSWORD POLICY REPORT -----")
for description, passed in rules:
    print(f"{description}: {'PASS' if passed else 'FAIL'}")
    score += int(passed)

print(f"Password strength: {score}/5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")
