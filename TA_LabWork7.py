
# Bubble Sort

def bubble_sort(arr):
    n = len(arr)
    count_cmp = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            count_cmp += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr, count_cmp

# Insertion Sort

def insertion_sort(arr):
    n = len(arr)
    count_cmp = 0

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            count_cmp += 1
            arr[j + 1] = arr[j]
            j -= 1

        if j >= 0:
            count_cmp += 1

        arr[j + 1] = key

    return arr, count_cmp


# find max 
def find_max(arr):
    count_cmp = 0
    max_val = arr[0]

    for i in range(1, len(arr)):
        count_cmp += 1
        if arr[i] > max_val:
            max_val = arr[i]

    return max_val, count_cmp

# linear search

def linear_search(arr, target):
    count_cmp = 0
    for i in range(len(arr)):
        count_cmp += 1
        if arr[i] == target:
            return i, count_cmp
    return -1, count_cmp


# sum two matrix

def add_matrices(A, B):
    n = len(A)
    m = len(A[0])
    C = [[0]*m for _ in range(n)]
    count_add = 0

    for i in range(n):
        for j in range(m):
            C[i][j] = A[i][j] + B[i][j]
            count_add += 1

    return C, count_add
