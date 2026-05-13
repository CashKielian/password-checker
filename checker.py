password = input("Enter a password to test its strength:" )

password_length = len(password)

print("")

print("--- Security Assessment ---")

print("")

if password_length < 8:
  print("❌ Status: WEAK")
  print("Security Risk: This password is too short and easy to hack.")

else:
  print("✅ Status: STRONG")
  print("Good Job: this password meets the 8-character minimum standered")
