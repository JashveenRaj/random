d = {
    "Name" : "Jashveenraj",
    "Emp ID" : 1234,
    "Dept" : "BPO",
    "Salary" : 40000
}

print(d)
print("Emp Name: " , d["Name"])

d["Salary"] += d["Salary"]*0.10
print(d)

d["location"] = "Chennai"
print(d)

d.pop("Dept")
print(d)

for key in d:
    print(key)

for key in d.keys():
    print(key)

for value in d.values():
    print(value)

for key,value in d.items():
    print(key,":", value)