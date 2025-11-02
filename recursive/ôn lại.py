def sum(i, n):
    if i == n:
        return n
    else:
        return i + sum(i+1, n)
    
#tổng từ n -> 2 với 1
#tổng từ n -> 3 với 2 #tính trường hợp nhỏ hơn(2+...n = ?)

print(sum(1,3))

def sum2(n):
    if n == 1:
        return 1
    
    else:
        return sum2(n-1)
    
#tổng từ đầu cho đến n
#tổng từ đầu cho đến n-11

def star(i, n):
    if i == n:
        print('*'* n)
    else:
        print("*" * i, end="\n")
        return star(i+1, n)
    

star(1, 5)

def reverse(low, high, list):
    if low < high:
        list[low],list[high] = list[high], list[low]
        return reverse(low + 1, high - 1, list)
    
array = [1,2,3,4,5,56,6]
print(array)
reverse(0, len(array)-1, array)
print(array)

