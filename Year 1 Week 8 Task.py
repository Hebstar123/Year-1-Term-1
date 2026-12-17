import random

names = ["Gordon", "Percy", "Edward", "Duck", "Toby",
         "Henry", "Douglas", "Donald", "James", "Thomas"]
random.shuffle(names)

sentence = ""
for position, name in enumerate(names):
    if position == 0:
        sentence = f"{name}"
    elif position == len(names) - 1:
        sentence = f"{sentence} and {name}"
    else:
        sentence = f"{sentence}, {name}"

print(f"{sentence}.")
