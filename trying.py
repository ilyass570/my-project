import random
computer_Guess = random.randint(0,100)
print("***guess the number I choice***.")
user_Guess = int(input("Guess the number: "))
while user_Guess != computer_Guess:
    def difference(user_Guess):
         return  computer_Guess - user_Guess
    x = difference(user_Guess)
    if x > 50:
         print("your choice is too far (reduce it for 50 point.)")
         user_Guess = int(input("Guess the number: "))
         if x > 25:
              print("lower it more(reduce it for 5 to 20 point)")
              user_Guess = int(input("Guess the number: "))
              if x > 15:
                   print("you are very close")
                   user_Guess = int(input("Guess the number: "))
                   print(computer_Guess)
    elif x < 50:
         print("you are to far (add it to 50 points.)")
         user_Guess = int(input("Guess the number: "))
    elif x < 25:
         print("upper it more(add 5 to 20 points)")
         user_Guess = int(input("Guess the number: "))
    elif x < 15:
         print("you are very close.")
         user_Guess = int(input("Guess the number: "))
         print(computer_Guess)
    else:
         print("congratulaton ")
         print(computer_Guess)


