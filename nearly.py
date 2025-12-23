# nearly lucky number

n = input().strip()

count = sum(1 for ch in n if ch in "47")
print("YES" if count in (4, 7) else "NO")
