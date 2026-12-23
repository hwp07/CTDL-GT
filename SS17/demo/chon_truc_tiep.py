def selection_sort(a):
    for i in range(len(a) - 1):
        k = i

        for j in range(i + 1, len(a)):
            if a[j] < a[k]:
                k = j

        if k != j:
            a[k], a[i] = a[i], a[k]

arr = [2, 9 , 1, 36, 18]
