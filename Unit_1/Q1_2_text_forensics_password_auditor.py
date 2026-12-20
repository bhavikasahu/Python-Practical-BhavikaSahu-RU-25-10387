# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]
uppercase = sum(ch.isupper() for ch in paragraph)
lowercase = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = paragraph.count(" ")
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.isalpha() and w.lower() == w.lower()[::-1]]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask the middle of an email address or phone number for a safe preview.
def mask_value(value):
    if "@" in value:
        name, separator, domain = value.partition("@")
        return (name[:2] + "*" * max(1, len(name) - 2) + separator + domain) if name else "*" + separator + domain
    if value.isdigit() and len(value) >= 4:
        return "*" * (len(value) - 4) + value[-4:]
    return value[:2] + "*" * max(1, len(value) - 2)

print("Masked preview:", mask_value(words[0]) if words else "No text")

rules = [
    (len(password) >= 10, "At least 10 characters"),
    (any(ch.islower() for ch in password) and any(ch.isupper() for ch in password), "Mixed uppercase and lowercase"),
    (any(ch.isdigit() for ch in password), "Contains a digit"),
    (any(not ch.isalnum() and not ch.isspace() for ch in password), "Contains a symbol"),
    (not any(ch.isspace() for ch in password), "Contains no spaces")
]
print("\n--- PASSWORD AUDIT ---")
for passed, description in rules:
    print(("PASS: " if passed else "FAIL: ") + description)
score = sum(passed for passed, _ in rules)
print("Password strength:", score, "/ 5")
