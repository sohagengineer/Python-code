n=int(input("Enter the value of n: "))

match n :
    case 1:
        print("Saterday") 
    case 2:
        print("Sunday") 
    case 3:
        print("Monday") 
    case 4:
        print("Tuesday") 
    case 5:
        print("Wednesday")

    case 6:
        print("Thurseday") 
    case 7:
        print("Friday") 


day=4
match day:
    case 1|2|3|4|5:
        print("Today is weekend")
    case 6|7:
        print("I love weekend")

