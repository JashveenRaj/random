names = ["Alex", "John", "Sam"]
scores = [85, 90, 78]

for name,score in zip(names, scores):
    print(name,score)

print("\nSecond Example of variable length list")
names = ["Alex", "John", "Sam"]
scores = [85, 90]

for name, score in zip(names, scores):
    print(name, score)

print("\nThird example with Strict Mode")
for name, score in zip(names, scores, strict=True):
    print(name, score)