import random

score = 0

for i in range(5):
    a = random.randint(1, 12)
    b = random.randint(1, 12)
    ans = int(input(f"Q{i+1}: {a} x {b} = "))
    
    if ans == a * b:
        print("Correct!")
        score = score + 1
    else:
        print(f"Wrong! Answer = {a * b}")

print(f"\nYou got {score} out of 5")