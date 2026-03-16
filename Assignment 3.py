# Smart Input Program
user = {}
for item in ["name", "age", "hobby"]:
    value = input(f"Enter your {item}: ")
    user[item] = value
age = int(user["age"])
if age < 13:
    category = "a Child"
elif age < 20:
    category = "a Teenager"
elif age < 60:
    category = "an Adult"
else:
    category = "a Senior"
print("\n--- Personalized Message ---")
print(f"Hello {user['name']}!")
print(f"You are {age} years old , which means you are {category}.")
print(f"It's great that you enjoy {user['hobby']}!")
print("Keep learning and enjoying your hobby!")