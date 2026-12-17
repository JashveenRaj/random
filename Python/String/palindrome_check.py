def find_palindrome(s):
    str = s.lower()
    start = 0
    end = len(str)-1
    isPalindrom = True;
    while start<end:
        if str[start].isalnum() and str[end].isalnum():
            # print(f"Start {str[start]} == End {str[end]}")
            if str[start]==str[end]:
                # isPalindrom = True
                start+=1
                end-=1
            else:
                isPalindrom = False
                break
        elif not str[start].isalnum():
            start+=1
        elif not str[end].isalnum():
            end-=1
    return isPalindrom
            
s = "A man, a plan, a canal: Panama" # Positive Test Case
# s = "race a car" # Negative Test Case
# s= " " # Edge Case 1
# s = "!!!" # Edge Case 2
# s = "a" # Edge Case 3

print(find_palindrome(s))