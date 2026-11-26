# Given a string s, find if it is a palindrome. A string is considered a palindrome if it reads the same forwards and backwards.

# Input: s = "abba"
# Output: true
# Explanation: "abba" reads the same forwards and backwards, so it is a palindrome.

# Input: s = "abc" 
# Output: false
# Explanation: "abc" does not read the same forwards and backwards, so it is not a palindrome.

def palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

s = "abba"
# s = "abc"
pal = palindrome(s)
print(pal)
