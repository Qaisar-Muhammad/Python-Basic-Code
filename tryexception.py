while True:
    try:
        age =int(input("enter a age :"))
        break
    except ValueError:
        print ("invalid input....")


if age >18:
    print("you can play game ")
else:
    print("you can not play ")
