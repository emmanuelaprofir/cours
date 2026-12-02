class Sucre:
    def __init__(self, nom):
        self.nom = nom
        self.suivant = None

    def tomber(self):
        print(f"{self.nom} tombe")
        if self.suivant is not None:
            self.suivant.tomber()
        print(f"{self.nom} a fini de tomber")
        return 
if __name__ == "__main__":
    s1 = Sucre("s1")
    s2 = Sucre("s2")
    s3 = Sucre("s3")
    s4 = Sucre("s4")
    s1.suivant = s2
    s2.suivant = s3
    s3.suivant = s4
    s1.tomber()