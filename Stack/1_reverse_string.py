# Problem 1: Reverse a string using Stack.

def reverseString(text: str):
    stack = []
    n = len(text)
    for i in text:
        stack.append(i)

    reverse_string = []
    while stack:
        reverse_string.append(stack.pop())

    print(reverse_string)
    print("".join(reverse_string))
    

text = "PYTHON"
reverseString(text)