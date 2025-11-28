def add(a,b):
    if(type(a) is int and (type(b) is int) ):
        return a+b
    return "you entered invalid data type"

print(add("3","4"))


def add(a,b):
    if(type(a) is int and (type(b) is int) ):
        return a+b
    raise TypeError( "you entered invalid data type")

print(add("3","4"))