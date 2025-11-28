while True:
    try:
        number=int(input("enter a number:"))
        break
    except ValueError:
        print("you entered invalid type...")

    except:
        print("unexcepted error.")

    else:
        print(f'user input={number}')
        break
    finally:
        print("finally blocks............")