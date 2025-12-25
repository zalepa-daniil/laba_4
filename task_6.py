word = input()

for i in range(len(word)):
    part = word[i:]         
    if part == part[::-1]:   
        print(i)             
        break

    

