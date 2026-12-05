def twoSum(nums: list[int], target: int) -> list[int]:
    t = {}
    for i,v in enumerate(nums):
        k = target-v
        t[k] = i

    for i,v in enumerate(nums):
        if v in t and t[v] != i:
            return [i, t[v]]




# print(twoSum([2,7,11,15], 9))
# print(twoSum([3,2,4], 6))
# print(twoSum([3,3], 6))
# print(twoSum([-1,-2,-3,-4,-5], -8))


def freq(s: str):
    freqHash = {}
    for c in s:
        v = freqHash.get(c,0)
        freqHash[c] = v+1
    return freqHash

print(freq("jsdhfkjhsdkjhfkdngk"))

s1 = {1,2,3,1}
print(s1)