## RANDOM PASSWORD GENRATOR
lis = [1,2,3,4]
import random
print("1. 2 digit password")
print("2. 4 digit password")
print("3. 6 digit password")
print("4. random digit/word password")


ask = int(input("enter your command: "))

if ask not in lis:
        print("enter a valid command")
elif ask == 1:
            print(f"your password is {random.randint(10,99)}")
elif ask == 2:
            print(f"your password is {random.randint(1000,9999)}")
elif ask == 3:
            print(f"your password is {random.randint(100000,999999)}")
elif ask == 4:
        with open("password_list")as f:
                read = f.readlines()
                print(f"your random digti and word password is ({random.choice(read).strip()}) ")

