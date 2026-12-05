def isPalindrome(s: str) -> bool:

    s = [c.lower() for c in s if c.isalnum()]
    return s[::-1] == s

print(isPalindrome("A man, a plan, a canal: Panama"))


def rotate(self, nums: list[int], k: int) -> None:
    nums2 = nums[::]
    size = len(nums)
    for i in range(nums):
        j = (i + k) % size
        nums[j] = nums2[i]
    return nums