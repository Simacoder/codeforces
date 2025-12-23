# isAnagram challenge solution

def isAnagram(s:str, t:str) -> bool:
    if len(s) != len(t):
        return False
    
    freg = {}

    for c in s:
        freg[c] = freg.get(c, 0) + 1

    
    for c in t:
        if c not in freg:
            return False
        freg[c] -= 1

        if freg[c] < 0:
            return False
    return True

# example usage
if __name__ == "__main__":
    s = "anagram"
    t = "nagaram"
    result = isAnagram(s, t)
    print(f"Is '{s}' an anagram of '{t}'? {result}")        