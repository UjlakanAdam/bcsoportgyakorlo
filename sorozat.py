import random

def sorozat():
    lista=[]
    for i in range(0, 5):
        szam=random.randint(10, 20)
        lista.append(szam)
    return lista

def kiir(lista):
    for i in range (len(lista)):
        if i<len(lista)-1:
            print(f"{lista[i]}", end="-")
        else: 
            print(f"{lista[i]}", end="")

def kisebb(lista):
    kisebb=0
    szam1=0
    szam2=0
    for i in range (len(lista)):
        szam1=lista[i]
        if szam1<szam2:
            kisebb+=1
        szam2=szam1
    return kisebb

def konzol_kiir(kisebb):
    print(f"Kisebb számok száma: {kisebb}.")

def fajlba_ir(kisebb):
    f=open("vegeredmeny.txt", "w", encoding="utf-8")
    f.write(f"Kisebb számok száma: {kisebb}.")
    f.close()
