from Rendelesek import Rendelesek

def fajlbeolvasas():
    rendeles_lista=[]
    f=open("rendeles.txt", "r", encoding="utf-8")
    f.readline()
    rendelesek=f.readlines()
    f.close()

    for i in range (len(rendelesek)):
        sor=rendelesek[i].strip().split("-")
        rendeles=Rendelesek(sor[0], sor[1], sor[2])
        rendeles_lista.append(rendeles)
        print(rendelesek)
        return rendelesek

def rendelesek_szama(rendelesek):
    print(len(rendelesek))


