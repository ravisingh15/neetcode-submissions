class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_table={}
        unique_numbers = set(nums)
        
        for i in unique_numbers:
            freq_table[i] = 0
        for j in nums:
            freq_table[j] += 1
        
        return sorted(freq_table, key=freq_table.get, reverse=True)[:k]
        