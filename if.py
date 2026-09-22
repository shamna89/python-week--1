age= 15

if age >=18:
    print("adult")
elif age >=13:
    print("teenager")
else:
    print("child")        

# //matchcase
day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")


        signal = "red"

match signal:
    case "red":
        print("Stop")
    case "yellow":
        print("Wait")
    case "green":
        print("Go")
    case _:
        print("Invalid signal")