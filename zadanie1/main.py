import random

# 1. Сортировка пузырьком (Bubble Sort) - 2 балла
def bubble_sort(arr):
    n = len(arr)
    # Проходим по массиву несколько раз
    for i in range(n):
        # Последние i элементов уже на своих местах
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Меняем местами, если текущий больше следующего
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 2. Сортировка слиянием (Merge Sort) - 4 балла
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Делим массив пополам
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    
    return merge(left_half, right_half)

def merge(left, right):
    result = []
    i = j = 0
    
    # Сравниваем элементы и добавляем меньший в результат
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Добавляем оставшиеся элементы
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# 3. Быстрая сортировка (Quick Sort) - 4 балла
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Выбираем опорный элемент (например, из середины)
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

# --- БЛОК ДЛЯ ПРОВЕРКИ РАБОТЫ КОДА ---
if __name__ == "__main__":
    # Создаем случайный массив для теста
    original_array = [64, 34, 25, 12, 22, 11, 90, 5]
    
    print("Исходный массив:", original_array)
    print("-" * 30)
    
    print("Bubble Sort:", bubble_sort(original_array.copy()))
    print("Merge Sort: ", merge_sort(original_array.copy()))
    print("Quick Sort: ", quick_sort(original_array.copy()))
