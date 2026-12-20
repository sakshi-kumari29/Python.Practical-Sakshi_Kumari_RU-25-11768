"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 1
Question Number: 1.2
"""

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- Text Report ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.lower().strip(".,!?") == w.lower().strip(".,!?")[::-1]]
print("Palindrome words:", palindrome_words)
print("Reversed words:", [w[::-1] for w in words])

# Simple masking example for email-like text
masked = re.sub(r'([A-Za-z0-9])([A-Za-z0-9._%+-]*)(@[A-Za-z0-9.-]+)', r'\1***\3', paragraph)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(ch.islower() for ch in password) and any(ch.isupper() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]
print("\n--- Password Check ---")
labels = ["At least 10 characters", "Uppercase and lowercase", "Contains a digit",
          "Contains a symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(label + ":", "Passed" if passed else "Not passed")
score = sum(rules)
print("Password strength:", score, "/ 5")
