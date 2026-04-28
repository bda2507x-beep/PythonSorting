import random


class Sorter:
    def basic_sort(self, arr):
        arr_copy = arr.copy()
        n = len(arr_copy)
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if arr_copy[j] > arr_copy[j + 1]:
                    arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
        return arr_copy

    def advanced_sort(self, arr):
        arr_copy = arr.copy()
        self._quick_sort_iterative(arr_copy)
        return arr_copy

    def _quick_sort_iterative(self, arr):
        stack = [(0, len(arr) - 1)]

        while stack:
            low, high = stack.pop()
            if low < high:
                pi = self._partition(arr, low, high)
                stack.append((low, pi - 1))
                stack.append((pi + 1, high))

    def _partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def print_array(self, arr):
        print(arr)

    def generate_random_array(self, size):
        return [random.randint(1, 10000) for _ in range(size)]
