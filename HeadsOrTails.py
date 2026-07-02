import random

heads_count = 0
tails_count = 0

print("Who are you?")
name = str(input("> "))
print(f"Hello, {name}!")

print("Tossing a coin...")
for i in range(3):
    random_value = random.randint(0, 1)
    if random_value == 0:
        print(f"Round {i + 1} : Heads")
        heads_count += 1
    else:
        print(f"Round {i + 1} : Tails")
        tails_count += 1

print(f"Heads: {heads_count}, Tails: {tails_count}")

if heads_count > tails_count:
    print(f"{name} won")
else:
    print(f"{name} lost")