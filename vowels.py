# remove a vowels from a string and convert it to lowercase add a . before each consonant

s = input().lower()

vowels = set("aeiouy")

results = ""

for ch in s:
    if ch not in vowels:
        results += "." + ch
print(results)