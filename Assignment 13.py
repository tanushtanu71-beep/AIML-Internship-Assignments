# Simple Spam Classifier


emails = [
    {"text": "Win a free mike for singing now!", "label": 1},
    {"text": "Meeting at 10am tomorrow", "label": 0},
    {"text": "Congratulations, you won a prize in music competition!", "label": 1},
    {"text": "Please find the report attached", "label": 0}
]

# Spam keywords
spam_words = ["free", "win", "prize"]

print("Email Predictions:\n")

for email in emails:
    count = 0
    text = email["text"].lower()

    # Check for spam words
    for word in spam_words:
        if word in text:
            count += 1

    # Simple rule: any spam word → Spam
    if count > 0:
        prediction = "Spam"
    else:
        prediction = "Not Spam"

    print("Email:", email["text"])
    print("Prediction:", prediction, "| Actual:", "Spam" if email["label"] == 1 else "Not Spam")
    print()

# Possible mistakes
print("Possible Mistakes:")
print("1. False Positive: normal email marked as spam")
print("2. False Negative: spam email missed if it has no keywords")