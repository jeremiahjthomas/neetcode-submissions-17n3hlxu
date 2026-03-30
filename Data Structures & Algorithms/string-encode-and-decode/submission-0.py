class Solution:
    def encode(self, strs: List[str]) -> str:
        en = ""
        for word in strs:
            en += "asdlfjaslkjdflaskjdflkajsldfkjlask asdlkfjlaskdjflkasjdlfkjasjldfkj"
            en+=str(word)
        return en

    def decode(self, s: str) -> List[str]:
        #4neet4code4love3you
        return s.split("asdlfjaslkjdflaskjdflkajsldfkjlask asdlkfjlaskdjflkasjdlfkjasjldfkj")[1:]
        
        

