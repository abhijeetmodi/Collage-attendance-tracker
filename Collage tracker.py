n = int(input("Enter the total number of days you were present in the class: "))
y = int(input("Enter the total of the days classes were held: "))

if n / y > 0.75:
    print("you are eligible to sit in the exam")
    c = "bunk"
elif n / y == 0.75:
    print("you are eligible to sit in exam but you are at borderline")
    c = "bunk"
else:
    print("you are not eligible to sit in the exam")
    c = "attend"

p = input("Do you want to know how many more classes you can bunk or attend to be eligible for the exam? (y/n): ")

if p == "y":
    if c == "bunk":
        x = n / 0.75
        k = int(x - y)
        print("you can miss", k, "more classes and still be eligible to sit in the exam")
    if c == "attend":
        v = (0.75 * y - n) / 0.25
        v = int(v) + 1
        q = int(input("enter the number of classes left to attend: "))
        if q < v:
            print("you are cooked buddy")
        else:
            print("you need to attend", v, "more classes to be eligible to sit in the exam")
else:
    print("Thank you for using the attendance tracker")