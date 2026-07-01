word = input()

count = 1
letter = ''
bigger = 0
for i in range(len(word)-1 ):
    if word[i] == word[i+1]:
        count +=1

        if count > bigger:
            bigger = count
            letter = word[i]
    else:
        count = 1 

print(letter,bigger)
