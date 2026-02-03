def check(word1: str, word2: str):
    
    def isogram(word:str)->bool:
        word_dict={}
        for character in word:
            word_dict[character]=word_dict.get(character,0)+1
    
        isogram=True
        
        values=list(word_dict.values())
        isogram_len=values[0]

        for word_count in values:
            if word_count != isogram_len:
                isogram = False
                break
        return isogram
    
    print(f"¿{word1} es un isograma?: {isogram(word1)}")
    print(f"¿{word2} es un isograma?: {isogram(word2)}")

check("radar", "pythonpythonpythonpython")