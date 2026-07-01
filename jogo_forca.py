import random
words = ['arara','baleia','carro']
sort_word = random.choice(words)
display = []
for letra in sort_word:
    display.append('_')
print(display)
guessed_letters = []
found = False
ragdoll = 0
while ragdoll < 6:
    found = False
    trying = input('just say one word, or u can risk everything ').lower().strip()
    if trying in guessed_letters:
        print('you already used this letter')
        continue
    if len(trying) == 1:  
        for i in range(len(sort_word)):
            if sort_word[i] == trying:
                display[i] = trying
                found = True
        guessed_letters.append(trying)
        
        print(" ".join(display))
        if not found:
            ragdoll += 1 
            print(f"Wrong! {6 - ragdoll} lives left.")   
        if '_' not in display:
            print('win')
            break
    elif len(trying) != len(sort_word):
        print('The word you writter have diferent length')
        continue
    else:
        if trying == sort_word:
            print('u win')
            break
        else:
            ragdoll = 6
            break
if ragdoll == 6:
    print("You lose!")
    print(f"The word was: {sort_word}")