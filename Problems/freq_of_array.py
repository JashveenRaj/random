import json

arr = [1,4,3,2,4,5,6,7,8,9,0,9,8,7]
arr.sort()
freq={}
for i in arr:
   freq[i] = freq.get(i, 0) + 1

formatted = json.dumps(freq, indent=2)
print(formatted)
