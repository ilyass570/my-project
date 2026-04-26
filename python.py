members = {
    "Hassan":"member1",
    "Ilyass":"member2",
    "Sihame":"member3"
}
name = input("please enter your name: ").capitalize().strip()
if name in members.keys():
    choice_user = input("do you want to modifier your name?: ").lower().strip()
    if choice_user == "yes":
        modifier = input("modifier your name: ")
        if modifier:
            changing = members.pop(name)
            members[modifier] = changing
            print(members)
            print("your name modified successfuly.")
        else:
            print("you don't entred any thing try later.")
    elif choice_user == "no":
        removing = input("do you want to remove your name?: ").lower().strip()
        if removing == "yes":
            del members[name]
            print(members)
            print("your name have removed sucessfuly.")
        elif removing == "no":
            print("Thank you for your time see you later.")
        else:
          print("please enter the correct value (yes or no).")
    else:
      print("please enter the correct value (yes or no).")
elif name not in members.keys():
    print("your name is not in the list you can add it")
    name_add = input("please add your name here: ").capitalize().strip()
    if name_add:
     members.update({name_add:"member4"})
     print(members)
     print("your name added")
    else:
       print("please enter your name.")

