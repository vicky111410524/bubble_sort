# bubble_sort.py

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # 交換位置
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# 測試資料
numbers = [20, 25, 12, 18, 56, 78, 9, 2, 10, 29, 7, 8, 13]

print("原始資料：")
print(numbers)

bubble_sort(numbers)

print("排序後：")
print(numbers)
