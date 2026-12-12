# Problem: Given a string containing brackets (), {}, and [], determine whether the brackets are valid.
# A string is valid if:
# 1. Every opening bracket has a corresponding closing bracket.
# 2. Brackets close in the correct order.
# 3. Every closing bracket matches the most recent unmatched opening bracket.


def isValid(s):
    stack = []

    for char in s:

        if char == '(' or char == '{' or char == '[':
            stack.append(char)

        else:
            if not stack:
                return False

            top = stack[-1]

            if char == ')' and top == '(':
                stack.pop()

            elif char == '}' and top == '{':
                stack.pop()

            elif char == ']' and top == '[':
                stack.pop()

            else:
                return False

    return len(stack) == 0


print(isValid("()"))
print(isValid("()[]{}"))
print(isValid("(]"))
print(isValid("([)]"))
print(isValid("{[]}"))