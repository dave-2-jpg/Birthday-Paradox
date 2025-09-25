import random



def check_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        else:
            seen.add(x)
birthdays = [x for x in range(1, 366)]

while True:
    try:
        people = int(input("How many people in the room?: "))
        if people < 0:
            print("1+ Person(s) must be in the room!")
        else:
            break
    except ValueError:
        print("Invalid!")


SharedBirthday = 0
for i in range(1, 101):
    group = []
    for j in range(1, people):
        group.append(random.choice(birthdays))
    if check_duplicate(group):
        SharedBirthday += 1
print(f"Percentage: {SharedBirthday}%")


