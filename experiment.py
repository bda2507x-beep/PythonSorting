from sorter import Sorter
from searcher import Searcher
import time


class Experiment:
    def __init__(self):
        self.sorter = Sorter()
        self.searcher = Searcher()

    def measure_sort_time(self, arr, sort_type):
        start = time.perf_counter_ns()
        if sort_type == "basic":
            result = self.sorter.basic_sort(arr)
        else:
            result = self.sorter.advanced_sort(arr)
        end = time.perf_counter_ns()
        return end - start, result

    def measure_search_time(self, arr, target):
        start = time.perf_counter_ns()
        result = self.searcher.search(arr, target)
        end = time.perf_counter_ns()
        return end - start, result

    def run_all_experiments(self):
        sizes = [10, 100, 1000]

        print("=" * 60)
        print("SORTING ALGORITHMS")
        print("=" * 60)

        for size in sizes:
            print(f"\nArray Size: {size}")

            arr = self.sorter.generate_random_array(size)
            basic_time, _ = self.measure_sort_time(arr, "basic")
            advanced_time, _ = self.measure_sort_time(arr, "advanced")
            print(f"  Random Array - Bubble: {basic_time} ns, Quick: {advanced_time} ns")

            arr_sorted = sorted(arr)
            basic_time, _ = self.measure_sort_time(arr_sorted, "basic")
            advanced_time, _ = self.measure_sort_time(arr_sorted, "advanced")
            print(f"  Sorted Array - Bubble: {basic_time} ns, Quick: {advanced_time} ns")

        print("\n" + "=" * 60)
        print("SEARCHING ALGORITHM")
        print("=" * 60)

        for size in sizes:
            arr = self.sorter.generate_random_array(size)
            target = arr[size // 2]
            search_time, index = self.measure_search_time(arr, target)
            print(f"Size: {size} - Binary Search: {search_time} ns, Found at index: {index}")