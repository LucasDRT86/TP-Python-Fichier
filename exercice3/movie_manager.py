from movie import Movie
import json

class MovieManager:

    def __init__(self,chemin_json : str):
        self.liste_films : list[Movie] = []
        self.chemin_json = chemin_json

    def load_from_json(self) -> list[Movie]:
        with open(self.chemin_json, 'r', encoding='utf-8') as fichier:
            data = json.load(fichier)
            return data

    def save_to_json(self):
        with open(self.chemin_json, 'w', encoding='utf-8') as fichier:
            json.dump(self.liste_films, fichier)

    def create_movie(self,titre : str ,date_de_sortie : str ,description : str):
        self.liste_films.append(Movie(titre,date_de_sortie,description))

    def generate_id(self) -> int :
        if not self.liste_films:
            return 1
        max_id = max(movie['id'] for movie in self.liste_films)
        return max_id + 1

    def create_movie(self,titre : str, date_de_sortie : str, description :str):
        movie_obj = Movie(titre, date_de_sortie, description)

        new_movie = {
            'id': self.generate_id(),
            'titre': movie_obj.titre,
            'date_de_sortie': movie_obj.date_de_sortie,
            'description': movie_obj.description
        }

        self.liste_films.append(new_movie)
        self.save_to_json()

    def get_all_movies(self) -> list[Movie] | None:
        try:
            return self.liste_films
        except Exception as e:
            print(e)


    def get_movie_by_title(self,titre) -> Movie | None:
        titre = titre.lower()
        for movie in self.liste_films:
            if movie['titre'].lower() == titre:
                return movie

        return None

    def update_movie_by_title(self,titre,new_titre,new_date_de_sortie,new_description):

        try:
            movie_to_update = self.get_movie_by_title(titre)
            if movie_to_update is not None:
                movie_to_update['titre'] = new_titre
                movie_to_update['date_de_sortie'] = new_date_de_sortie
                movie_to_update['description'] = new_description
                self.save_to_json()
        except Exception as e:
            print(e)

    def delete_movie_by_title(self,titre):
        movie_to_delete = self.get_movie_by_title(titre)
        if movie_to_delete is not None:
            self.liste_films.remove(movie_to_delete)
            self.save_to_json()