s = input()

count1 = s.count('1')
count2 = s.count('2')
count3 = s.count('3')

result = (
    ['1'] * count1 +
    ['2'] * count2 +
    ['3'] * count3
)

print("+".join(result))
