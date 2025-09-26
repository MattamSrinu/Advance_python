import random
while True:
    list=["srinu","sri","ram"]
    output=random.choice(list)
    print(output)
    z=input("do u want to test again(yes/no):")
    if z.lower()!="yes":
        print("exit")
        break
