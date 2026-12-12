class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for s in strs:
            if s == "":
                string += "0!"
            else:
                x = len(s)
                string += str(x) 
                string += "!"
                string += s
        return string

    def decode(self, s: str) -> List[str]:
        output = []
        state = 0
        curr = 0
        length = ""
        

        while curr < len(s) or state == 1:
            

            if state == 0:
                if s[curr] == "!":
                    state = 1
                else: 
                    length += s[curr]
                curr +=1

            elif state == 1:
                st = ""
                for i in range(int(length)):
                    st += s[curr]
                    curr += 1  
                length = ""
                output.append(st)
                state = 0

        return output

            

            
                
            