class Sucre:
    def __init__(self, nom):
        self.nom = nom

    def tomber(self):
        print(self.nom,"tombe")

if __name__== "__main__":
    sucres = [Sucre("s"+str(i)) for i in range(1,5)]
    for s in sucres:
        s.tomber()

#les instanciations ne dépendent pas l'une de l'autre et ne se connaissent pas