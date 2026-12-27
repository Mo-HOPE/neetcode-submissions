
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quickSort(nums, 0, len(nums) - 1)
        return nums

    def quickSort(self, arr: List[int], left: int, right: int) -> None:
        if left >= right:
            return

        pivot = arr[right]

        low = left
        mid = left
        high = right

        while mid <= high:
            if arr[mid] < pivot:
                arr[low], arr[mid] = arr[mid], arr[low]
                low += 1
                mid += 1

            elif arr[mid] > pivot:
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1

            else:
                mid += 1

        self.quickSort(arr, left, low - 1)
        self.quickSort(arr, high + 1, right)
