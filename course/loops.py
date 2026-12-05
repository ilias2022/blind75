
class Solution:
    def mergeAlternately2(self, word1: str, word2: str) -> str:
          maxlen = min(len(word1), len(word2))
          r = ""
          for i in range(maxlen):
              r+=word1[i]
              r+=word2[i]
          if len(word1) == len(word2):
              return r
          if len(word1) > len(word2):
              return r + word1[len(word2):]
          else:
              return r + word2[len(word1):]

    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = ""
        for c1, c2 in zip(word1, word2):
            s += c1 + c2
        return s + word1[len(word2):] + word2[len(word1):]

    
    def map_index(self, i: int, k: int, size: int) -> int:
        j = i + k
        if (j > (size - 1)):
            j = j - size
        return j % size

    def rotate2(self, nums: list[int], k: int) -> None:
        indexmap = {}
        size = len(nums)
        for i, v in enumerate(nums):
            indexmap[i] = self.map_index(i, k, size)

        nums2 = nums[:]

        for k, v in indexmap.items():
            nums[v] = nums2[k]


    def rotate(self, nums: list[int], k: int) -> None:
        nums2 = nums[:]
        for i, v in enumerate(nums):
            j  = (i + k) % len(nums)
            nums[j] = nums2[i]
        return nums
        
    
nums = Solution().rotate([1,2,3,4,5,6,7], 3)
print(nums)
