# Given an integer array arr[] and an integer ele the task is to the remove all occurrences of ele from arr[] in-place and return the number of elements which are not equal to ele. If there are k number of elements which are not equal to ele then the input array arr[] should be modified such that the first k elements should contain the elements which are not equal to ele and then the remaining elements.
# Note: The order of first k elements may be changed.

# Input: arr[] = [0, 1, 3, 0, 2, 2, 4, 2], ele = 2
# Output: 5
# Explanation: The answer is 5 because there are 5 elements which are not equal to 2 and arr[] will be modified such that the first 5 elements contain the elements which are not equal to 2 and remaining elements can contain any element. So, modified arr[] = [0, 1, 3, 0, 4, _, _, _]
# GFG: https://www.geeksforgeeks.org/dsa/remove-element/


def remove_element(arr, ele):
    k=0
    for i in range(len(arr)):
        if arr[i] != ele:
            arr[k], arr[i] = arr[i], arr[k]
            k += 1
    return k

arr = [0, 1, 3, 0, 2, 2, 4, 2]
ele = 2
k = remove_element(arr, ele)
print(f"After remove {ele} from list: ", k) # After remove 2 from list:  5
print("Remaining elements: ", arr[:k])      # Remaining elements:  [0, 1, 3, 0, 4]