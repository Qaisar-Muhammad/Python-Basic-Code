import json

# d = {
#     'course_name': 'python programming',
#     'fees': 23000
# }

# f = json.dumps(d)  # converts dictionary to JSON string
# print(type(f))
# print(f)

d =' {"course_name":"python programming","fees": 23000}'

f = json.loads(d)  # converts dictionary to JSON string
print(type(f))
print(f)
