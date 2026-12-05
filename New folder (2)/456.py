number = float(input("Enter a number: "))

if number > 0:
    print("this number is positive")
elif number < 0:
    print("this number is negative")
else:
    print("this number is zero")

age = int(input("Enter your age: "))

if age < 0:
    print("wrong info")
elif age <= 12:
    print("you are a child")
elif age <= 19:
    print("you are an adult")
elif age <= 64:
    print("you are a grown-up")
elif age <= 120:
    print("you are old")
else:
    print("you are a mage")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a > b and a > c:
    print(a)
elif b > a and b > c:
    print(b)
else:
    print(c)
day = int(input("Enter a number from 1 to 7: "))

if day == 1:
    print("ორშაბათი")
elif day == 2:
    print("სამშაბათი")
elif day == 3:
    print("ოთხშაბათი")
elif day == 4:
    print("ხუთშაბათი")
elif day == 5:
    print("პარასკევი")
elif day == 6:
    print("შაბათი")
elif day == 7:
    print("კვირა")
else:
    print("i dont know what that day is")
number = float(input("Enter a number: "))

if number > 50:
    print(number * 5)
else:
    print(number ** 2)
password = input("Enter password: ")

if password == "goa123":
    print("Password is correct!")
else:
    print("Incorrect password!")