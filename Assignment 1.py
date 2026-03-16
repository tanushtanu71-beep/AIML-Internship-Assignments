correct_username = "tanush"
correct_password = "abcd1234"
print("=== Login System ===")
username = input("Enter your username: ")
password = input("Enter your password: ")
if username == correct_username:
    if password == correct_password:
        print("Login successful! Access granted.")
    else:
        print("Incorrect password.")
else:
    print("Username not found...")