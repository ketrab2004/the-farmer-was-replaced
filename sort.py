def swap(list, i1, i2):
    list[i1], list[i2] = list[i2], list[i1]

def reverse(list):
    l = len(list)
    for i in range(l // 2):
        swap(list, i, l - i - 1)
    return list

def default_comp(a, b):
    return a < b

def bubble(list, comp = default_comp):
    for max in range(len(list), 1, -1):
        swapped = False
        for i in range(max - 1):
            if not comp(list[i], list[i+1]):
                swap(list, i, i+1)
                swapped = True
        if not swapped:
            break

def quicksort(list, comp = default_comp, max = -1, min = 0):
    if len(list) <= 1:
        return

    if max < 0:
        max = len(list) - 1
    rang = max-min
    if rang <= 0:
        return
        
    pivot = random() * (rang) // 1 + min
    pivot_value = list[pivot]
    
    swap(list, pivot, max)
    i = min
    for j in range(min, max):
        if comp(list[j], pivot_value):
            swap(list, i, j)
            i = i + 1
    swap(list, i, max)
    
    quicksort(list, comp, i-1, min)
    quicksort(list, comp, max, i+1)
    