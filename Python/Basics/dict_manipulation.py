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