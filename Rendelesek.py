class Rendelesek:
    def __init__(self, szam, db, mennyiseg):
        self.szam=szam
        self.db=db
        self.mennyiseg=mennyiseg

    def __str__(self):
        return f"{self.szam} {self.db} {self.mennyiseg}" 