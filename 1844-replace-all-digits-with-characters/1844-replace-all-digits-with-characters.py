class Solution:
    def replaceDigits(self, s: str) -> str:
        st=[]
        for i in s:
            if i.isdigit():
                st.append(chr(ord(st[-1])+int(i)))
            else:
                st.append(i)
        return "".join(st)        