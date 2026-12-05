from pprint import pprint


def runningSum(nums: list[int]) -> list[int]:
    r = []
    runningSum = 0
    for v in nums:
        runningSum += v
        r.append(runningSum)
    return r


if __name__ == "__main__":
    pprint(runningSum([2,3,4]))
