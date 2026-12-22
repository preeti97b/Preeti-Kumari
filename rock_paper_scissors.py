
a =input("choice rock,paper,scissors:")
b =input("choice rock,paper,scissors:")
if a=="rock":
    if b=="rock":
        print("draw")
    elif b=="paper":
        print("b wins")
    elif b=="scissors":
        print("a wins")

elif a=="scissors":
    if b=="rock":
        print("b wins")
    elif b=="paper":
        print("a wins")
    elif b=="scissors":
        print("draw")

elif a=="paper":
    if b=="rock":
        print("a wins")
    elif b=="paper":
        print("draw")
    elif b=="scissors":
        print("b wins")