#1
temp = input("matn kiriting: ")
numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
harflar = 0
probel = 0
son = 0
for harf in temp:
    if harf == " ":
        probel += 1
    elif harf in numbers:
        son += 1
    else:
        harflar += 1
print("harf:", harflar, " son: ", son, " probel: ", probel)
#2
a=int(input("Son kiriting: "))
juft=0
toq=0
for i in range(1,a+1):
    if i%2==0:
        juft+=i
    else:
        toq+=i
print(juft,toq)
#3
import random
son = (1,2,3,4,5,6,7,8,9,10)
son1= random.choice(son)
for qol in range(1, 6):
    harf = input("son kirit: ")
    if harf == son1:
        print(f"zor san topdin {qol}")
        break
    else:
        print("Topomadin:")
else:
    print(f"Topomadin {son1} son shuyidi hahaha!")
#4
