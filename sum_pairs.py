arr = [1,2,3,4,5]

for i in arr:
    for j in range(i+1):
        if arr[i]+arr[j] == arr[j]:
            print(arr[j])
        else:
            print("Null Sum Pairs")






