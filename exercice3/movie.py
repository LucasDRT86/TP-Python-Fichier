from datetime import datetime

class Movie:

    def __init__(self,titre : str, date_de_sortie : str, description : str):
        self._titre = self.normaliser_titre(titre)
        self.date_de_sortie = self.valider_date(date_de_sortie)
        self.description = description

    @property
    def titre(self):
        return self._titre

    @titre.setter
    def titre(self,titre):
        self._titre = titre

    def normaliser_titre(self,titre):
        return titre.title()

    def valider_date(self,date):
        try :
            datetime.strptime(date,"%Y-%m-%d")
            return date
        except ValueError:
            print("Format de date invalide")
            return date

    def __str__(self):
        return f"titre : {self.titre}  \ndate de sortie :({self.date_de_sortie}\ndescription : {self.description})"
