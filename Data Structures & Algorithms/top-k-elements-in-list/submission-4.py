class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}
        c=0
        L=[]
        for i in nums:
            key=i
            if key not in dict:
                dict[key]=0
            dict[key]=dict[key]+1    
        sorted_items = sorted(dict.items(), key=lambda kv: kv[1], reverse=True)
        for i in range(k):
            L.append(sorted_items[i][0])  
        return L        

            


        