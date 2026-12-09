class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i = 0
        for k in range(m, m+n):
            nums1[k] = nums2[i]
            i += 1
        return nums1.sort()