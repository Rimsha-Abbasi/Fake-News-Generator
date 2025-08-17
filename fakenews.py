import random
SUBJECTS = [
    "Government officials", "Celebrities", "Scientists", "AI systems", 
    "Big Tech companies", "Politicians", "Doctors", "Teachers"
]

ACTIONS = [
    "hiding the truth about", "manipulating data on", "profiting from",
    "covering up evidence of", "secretly controlling", "lying about",
    "experimenting with forbidden", "suppressing information about"
]

LOCATIONS = [
    "secret labs", "underground facilities", "private meetings",
    "classified documents", "hidden servers", "remote locations"
]
print("===========Fake Breaking News Generator============= ")
print("Creating sensational headlines...\n")

while True:
    subject=random.choice(SUBJECTS)
    action=random.choice(ACTIONS)
    locations=random.choice(LOCATIONS)
    print("==========Breaking News============")

    headline=f"BREKING NEWS: {subject} {action} {locations}"
    print(headline)

    user_input=input(" Do You want another headline? yes/no: ")
    if user_input=="yes":
        continue
    else:
        break
