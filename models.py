# models.py
class Movie:
    def __init__(self, json_data, cast=None):
        self.id = json_data.get("id")
        self.title = json_data.get("title") or json_data.get("name")
        self.release_date = json_data.get(
            "release_date") or json_data.get("first_air_date")
        self.overview = json_data.get("overview")
        self.poster_path = json_data.get("poster_path")
        self.vote_average = json_data.get("vote_average")
        self.genres = json_data.get("genre_ids", [])
        self.cast = cast if cast is not None else []

    def get_full_poster_url(self):
        if self.poster_path:
            return f"https://image.tmdb.org/t/p/w500{self.poster_path}"
        return "https://via.placeholder.com/500x750?text=No+Image"

    def get_release_year(self):
        if self.release_date:
            return self.release_date.split("-")[0]
        return "N/D"

    # Métodos agregados para que la plantilla index.html funcione
    def get_rating(self):
        if self.vote_average is not None:
            return round(self.vote_average, 1)
        return "N/D"

    def get_genres(self):
        # Mapa de géneros para traducir los IDs a nombres.
        # En una aplicación más robusta, esto se obtendría dinámicamente de la API.
        genre_map = {
            28: 'Acción', 12: 'Aventura', 16: 'Animación', 35: 'Comedia', 80: 'Crimen',
            99: 'Documental', 18: 'Drama', 10751: 'Familia', 14: 'Fantasía',
            36: 'Historia', 27: 'Terror', 10402: 'Música', 9648: 'Misterio',
            10749: 'Romance', 878: 'Ciencia Ficción', 10770: 'Película de TV',
            53: 'Suspense', 10752: 'Guerra', 37: 'Western'
        }

        genre_names = [genre_map.get(genre_id, 'Desconocido')
                       for genre_id in self.genres]
        return genre_names if genre_names else ["N/D"]

    def get_description(self):
        return self.overview if self.overview else "No hay descripción disponible."
