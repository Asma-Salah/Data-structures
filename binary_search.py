def b_search(arr, target):
  low = 0
  high = len(arr) - 1

  while low<= high:
    mid = (low + high) // 2
   
    if target == arr[mid]:
      return mid
    elif target < arr[mid]:
      high = mid -1
    else:
      low = mid +1
      # target is not present in the array
  return -1
arr = [2,3,4,10,40]
target = 10
result = b_search(arr, target)
if result != -1:    
  print("Element is present at index", str(result))
else:
  print("Element is not present in array")