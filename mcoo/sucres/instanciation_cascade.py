class Sucre:

    compteur = 1

    def __init__(self, nom = ""):
        self.nom = f"s{Sucre.compteur}"
        self.suivant = None
        print(f"instanciation de {self.nom}")
        Sucre.compteur += 1
        if Sucre.compteur < 4 :
            self.suivant: Sucre = Sucre()

    def tomber(self):
        print(f"{self.nom} tombe")
        if self.suivant is not None:
            self.suivant.tomber()
        print(f"{self.nom} a fini de tomber")
        return 
    
if __name__ == "__main__":
    s1 = Sucre("s1")
    s1.tomber()