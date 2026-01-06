def bejelentkezes():
    email=input("Írja be az email címét!")
    email2=input("Ismétélje meg az email címét!")
    if email==email2:
        jelszo=input("Adja meg a jelszavát!")
        if jelszo!="":
            print(f'Sikeres bejelentkezés {email}!')
        else:
            print("Sikertelen bejelentkezés (üres jelszó).")
    else: 
        print("Sikertelen bejelentkezés (email címmek nem egyeznek).")

