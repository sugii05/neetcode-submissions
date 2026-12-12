class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hashset1 = dict()
        

        for l in s:
            if l in hashset1:
                hashset1[l] += 1

            else:
                hashset1[l] = 1
        
        for l in t:
            if l not in hashset1:
                return False

            else:
                hashset1[l] -= 1
                if hashset1[l] < 0:
                    return False
        
        return True

            
            

        
        



            





        
        