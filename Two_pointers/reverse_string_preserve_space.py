# Reverse a string preserving spaces
# Given a string s, reverse the string without altering the positions of the spaces.
# nput: s = "internship at geeks for geeks"
# Output: skeegrofsk ee gtapi hsn retni
# Explanation : Reversing the characters without spaces "skeegrofskeegtapihsnretni" and inserting space at original place"skeegrofsk ee gtapi hsn retni"

# Naive Apporach - Time O(n), Space O(n)
# def reverseString(s):
#     n = len(s)
#     result = ['\0'] * n
#     for i in range(n):
#         if s[i] == ' ':
#             result[i] = ' '

#     j = n - 1
#     for i in range(n):
#         if s[i] != ' ':
#             while result[j] == ' ':
#                 j -= 1

#             result[j] = s[i]
#             j -= 1
#     return ''.join(result)

# s = "internship at geeks for geeks"
# print(reverseString(s))


# Two-pointers Approach - Time O(n), Space O(1)
def reverseString(s):
    s = list(s)
    start = 0
    end = len(s) - 1

    while start < end:
        if s[start] == ' ':
            start += 1
            continue
        elif s[end] == ' ':
            end -= 1
            continue
        else:
            s[start], s[end] = (s[end], s[start])
            start += 1
            end -= 1
    return ''.join(s)


s = "internship at geeks for geeks"
print(reverseString(s))