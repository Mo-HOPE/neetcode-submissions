class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.mergeSort(nums)

    def mergeSort(self, arr: List) -> List:
        
        if len(arr) <= 1:
            return arr

        left_arr = self.mergeSort(arr[0:len(arr)//2])
        right_arr = self.mergeSort(arr[len(arr)//2:])

        left_ptr = right_ptr = 0
        merged_arr = []

        while left_ptr < len(left_arr) and right_ptr < len(right_arr):
            if left_arr[left_ptr] <= right_arr[right_ptr]:
                merged_arr.append(left_arr[left_ptr])
                left_ptr += 1
            else:
                merged_arr.append(right_arr[right_ptr])
                right_ptr += 1
        
        if left_ptr >= len(left_arr):
            while right_ptr < len(right_arr):
                merged_arr.append(right_arr[right_ptr])
                right_ptr += 1
        else:
            while left_ptr < len(left_arr):
                merged_arr.append(left_arr[left_ptr])
                left_ptr += 1
        
        return merged_arr 

    