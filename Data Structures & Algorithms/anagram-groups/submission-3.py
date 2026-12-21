from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hash map 
        # we keep the sorted occurence as a key 
        # if the word , when sorted is the same , we can say they are anagrams
        # then we can just return all the values 
        hash_map = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word)) 
            hash_map[key].append(word) 

        return list(hash_map.values())
 
