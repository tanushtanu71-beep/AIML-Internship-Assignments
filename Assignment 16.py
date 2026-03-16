
weather = input("Weather (Sunny/Overcast/Rain): ").lower()
temperature = input("Temperature  (Hot/Mild/Cool): ").lower()
windy = input("Is it windy? (yes/no): ").lower()


if weather == "sunny":
    if windy == "yes":
        play = "No"
    else:
        play = "Yes"
elif weather == "overcast":
    play = "Yes"
elif weather == "rain":
    if windy == "yes":
        play = "No"
    else:
        play = "Yes"
else:
    play = "No"  # default


print("\nDecision: Should you play outside?", play)