def factorial(n):
    if n == 1:
        return 1
    
    else:
        return n * factorial(n-1)

# print(factorial(5))

def fac_2(i, n):
    
    if i >= n:
        return i 
    
    else:
        return i * fac_2(i+1, n)
    
# print(fac_2(1, 5))

def sum_1(i, n):
    #start must be 1
    if i == n:
        return i
    
    else:
        return i + sum_1(i+1, n)
    #keeping sum_1(..., n) to keep its structure

# print(sum_1(1, 3))

def sum_2(n):
    if n == 1:
        return 1
    
    else:
        return n + sum_2(n-1)
    
# print(sum_2(3))

def fraction_sqnc(i, n):
    if i < n:
        # print(3**((-1)**i*i), end='\n')
        print(pow(3, pow(-1, i) * i))
        fraction_sqnc(i + 1, n)
        

# fraction_sqnc(0, 4)

def star(i, n):
    # if i == n:
    #     print("*"*i, end="\n")

    # else:
    #     print("*" * i, end="\n")
    #     star(i + 1, n)
    if i <= n:
        print("*"*i)
        star(i+1, n)
        

# star(1, 5)


def reverse_array(arr, low, high):
    if low <= high:
        arr[low],arr[high] = arr[high], arr[low]
        reverse_array(arr, low+1, high-1)


arr = [1,2,3,4,5,6]
print(arr)
# reverse_array(arr, 0, len(arr)-1)
# print(arr)

def binary_search_recursive(arr, low, high, target):
    mid = (low+high)//2

    if low > high:
        return -999
    
    if target == arr[mid]:
        return mid
    
    else:
        if arr[mid] < target:
            return binary_search_recursive(arr, mid+1, high, target)

        else:
            return binary_search_recursive(arr, low, mid-1, target)

# print(binary_search_recursive(arr,0, len(arr)-1, 0))
