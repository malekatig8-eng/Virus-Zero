class Machine:
    def __init__(self, nom):
        self.nom = nom
        self.etat = "SAIN"

    def __str__(self):
        return f"{self.nom} - {self.etat}"