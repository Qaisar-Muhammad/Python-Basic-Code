import pandas

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pandas.DataFrame(mydataset)

print(myvar.loc[0 : 1])  # loc is used for row location
#refer to the named index:
print(myvar.loc[1])


# import pandas as pd

# print(pd.__version__)
# a = [1, 7, 2]

# # myvar = pd.Series(a)
# myvar = pd.Series(a, index = ["x", "y", "z"])
# print(myvar)
# print(myvar["y"])



# calories = {"day1": 420, "day2": 380, "day3": 390}

# myvar = pd.Series(calories)

# print(myvar)


# calories = {"day1": 420, "day2": 380, "day3": 390}

# myvar = pd.Series(calories, index = ["day1", "day2"])

# print(myvar)