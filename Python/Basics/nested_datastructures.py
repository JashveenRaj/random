students = [
    {"name": "John", "marks": 85},
    {"name": "David", "marks": 92},
    {"name": "Sam", "marks": 78}
]

for i in students:
    print(i["name"], "Scored", i["marks"])

max_name = ""
maxi = float('-inf')
for i in students:
    if i["marks"]>maxi:
        maxi = i["marks"]
        max_name = i["name"]
print(max_name, "Scored highest")

sum = 0
count = 0
for i in students:
    sum+=i["marks"]
    count+=1
print("Avg: " , sum/count)

for i in students:
    if i["name"] == "Sam":
        i["mark"] = 88
print(students)