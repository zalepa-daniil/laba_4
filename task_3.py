text = input()

total_chars = len(text) 
lower_count = 0
upper_count = 0

for char in text:
    if char.islower():
        lower_count += 1
    elif char.isupper():
        upper_count += 1

lower_percent = (lower_count / total_chars) * 100
upper_percent = (upper_count / total_chars) * 100

print(f"{lower_percent:.2f} {upper_percent:.2f}")

