"""number=?

display ping if number/by 3
display pong if number/by 5
display ping pong if number/ by 15

"""

num=int(input("enter number"))

if num%15==0:
    print("ping pong")

elif num%5==0:
    print("pong")

elif num%3==0:
    print("ping")

else:
    print("invalid")