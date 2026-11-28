class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for i, num in enumerate(nums):
            excess = target - num

            if excess in dic.keys():
                return [dic[excess],i]
            else:
                dic[num] = i

        return []