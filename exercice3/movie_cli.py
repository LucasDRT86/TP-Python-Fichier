from movie_manager import MovieManager

class MovieCLI:
    def __init__(self):
        self.manager = MovieManager("data/movies.json")
        self.running = True

    def display_menu(self):
        print("1. Créer un film (CREATE)")
        print("2. Afficher les films (READ)")
        print("3. Modifier un film (UPDATE)")
        print("4. Supprimer un film (DELETE)")
        print("5. Quitter")

    def get_user_input(self):
        return input("Choisissez une option : ")

    def create_movie(self):
        titre = input("Entrez le titre du film : ")
        date_de_sortie = input("Entrez la date de sortie du film (YYYY-MM-DD) : ")
        description = input("Entrez la description du film : ")
        self.manager.create_movie(titre,date_de_sortie,description)

    def display_movies(self):
        if not self.manager.get_all_movies():
            print("Il n'y a pas encore de film dans la liste")
        for movie in self.manager.get_all_movies():
            print(movie)

    def update_movie(self):
        titre = input("Entrez le film à modifier: ")
        movie = self.manager.get_movie_by_title(titre)

        new_titre = input("Entrez le nouveau titre du film ou rien si pas de changement : ") or movie['titre']
        new_date_de_sortie = input("Entrez la nouvelle date de sortie (YYYY-MM-DD) ou rien : ") or movie['date_de_sortie']
        new_description = input("Entrez la nouvelle description ou rien : ") or movie['description']

        self.manager.update_movie_by_title(titre,new_titre,new_date_de_sortie,new_description)

    def delete_movie(self):
        titre = input("Entrez le film à supprimmer: ")
        movie = self.manager.get_movie_by_title(titre)

        if not movie:
            print(f"Aucun film trouvé avec le titre '{titre}'")
            return

        print("Êtes-vous sûr de vouloir supprimer ce film ? (oui/non): ")
        confirmation = self.get_user_input()

        if confirmation.lower() in ['oui', 'o', 'yes', 'y']:
            if self.manager.delete_movie_by_title(titre):
                print(f"Film {movie['titre']} supprimé avec succès")
        else:
            print("Suppression annulée")

    def run(self):

        print("Bienvenue dans l'application de gestion de films")

        while self.running:
            self.display_menu()
            choice = self.get_user_input()

            if choice == "1":
                self.create_movie()
            elif choice == "2":
                self.display_movies()

            elif choice == "3":
                self.update_movie()
            elif choice == "4":
                self.delete_movie()
            elif choice == "5":
                print("Aurevoir")
                self.running = False
            else:
                print("Choix invalide. Veuillez choisir une option entre 1 et 5")
