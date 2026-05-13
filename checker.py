# Asks the user to type a password to test
password = input("Enter a password to test its strength: ")

# checks the length of the password and saves it as 'password_length'
password_length = len(password)

print("")

print("--- Security Assessment ---")

print("")

# Uses simple logic to determine the password strength using if/else
if password_length < 8:
  print("❌ Status: WEAK")
  print("Security Risk: This password is too short and easy to hack.")

else:
  print("✅ Status: STRONG")
  print("Good Job: this password meets the 8-character minimum standard")
