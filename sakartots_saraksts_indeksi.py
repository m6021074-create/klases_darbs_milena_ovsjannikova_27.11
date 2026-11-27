#saraksts, izmantojot list
skaitli=[4, 8, 12, 16, 20, 24, 28, 32, 36]

print(skaitli)
print(skaitli[0])
print(skaitli[4])


#2. minēšanas spēle 
sakums=1
beigas=100

print("Iedomājies skaitli no 1 līdz 100!")

while sakums<=beigas:
    videjais = (sakums+beigas)//2
    atbilde=input("Vai tavs skaitlis ir " + str(videjais) +"? (lielāks/mazāks/jā):")

    if atbilde =="jā":
        print("Uzminēju!")
        break
    elif atbilde=="lielāks":
        sakums=videjais+1
    elif atbilde=="mazāks":
        beigas = videjais-1
