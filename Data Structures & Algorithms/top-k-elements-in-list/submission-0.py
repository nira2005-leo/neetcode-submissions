class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        arr = []
        for num, cnt in count.items():
            arr.apppend([cnt, num])
        arr.sort
        res = []
        while len(res) < 2:
            res.append(arr.pop()[1])
        return res    

