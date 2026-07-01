anagram1,anagram2 = input().lower().split()
new_anagram1 = sorted(anagram1)
new_anagram2 = sorted(anagram2)
if new_anagram1 == new_anagram2:
    print(1)
else:
    print(0)