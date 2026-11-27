#1. Izvadi skaitļus no 1 līdz 15 ieskaitot
for i in range(1, 16):
    print(i)

#2. No 1 līdz 30 saskaiti skaitļus, kas dalās ar 4, un aprēķini to summu
summa_dalās_ar_4=0

print("\nSkaitļi, kas dalās ar 4:")
for i in range(1, 31):
    if i % 4==0:
        print(i)
        summa_dalās_ar_4+=i

print("To summa: ", summa_dalās_ar_4)


#3. Ievadīt 5 skaitļus, aprēķināt to summu, kā arī atsevišķi saskaitīt pozitīvos, negatīvos skaitļus un nulles
summa=0
pozitīvo_skaits=0
negatīvo_skaits=0
nuļļu_skaits=0

for i in range(5):
    skaitlis = float(input(f"Ievadiet{i+1}. skaitli:"))
    summa+=skaitlis

    if skaitlis>0:
        pozitīvo_skaits+=1
    elif skaitlis<0:
        negatīvo_skaits+=1
    else:
        nuļļu_skaits+=1

print("Ievadīto skaitļu summa:", summa)
print("Pozitīvo skaitļu skaits:", pozitīvo_skaits)
print("Negatīvo skaitļu skaits:", negatīvo_skaits)
print("Nulles skaits:", nuļļu_skaits)
