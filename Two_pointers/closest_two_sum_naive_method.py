# Task: Given an integer array arr[], find the sum of any two elements whose sum is closest to zero.
# Note: In case if we have two ways to form sum closest to zero, return the maximum sum among them.
# [Naive Approach] Check Every Possible Pair - O(n^2) Time and O(1) Space

def closestToZero(arr):
    res = arr[0] + arr[1]

    # Store the indices of the first two elements
    result_indices = (0, 1)

    for i in range(len(arr) - 1):
        for j in range(i + 1, len(arr)):
            current_sum = arr[i] + arr[j]

            if abs(current_sum) < abs(res):
                res = current_sum
                result_indices = (i, j)

            elif abs(current_sum) == abs(res):
                if current_sum > res:
                    res = current_sum
                    result_indices = (i, j)

    return res, result_indices


if __name__ == '__main__':
    # arr = [0, -8, -6, 3]
    arr = [-7, 4, 1, -2]
    result, indices = closestToZero(arr)

    print("Sum:", result)
    print("Indices:", indices)
    print("Elements:", arr[indices[0]], arr[indices[1]])
