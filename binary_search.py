from array import *

def binary_search(target, arr):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        if (guess == target):
            return mid
        elif (guess > target):
            high = mid - 1
        else:
            low = mid + 1
        
    return None
    
arr = [16, 27, 77, 71, 70, 75, 48, 19, 110]
print(binary_search(71, arr))