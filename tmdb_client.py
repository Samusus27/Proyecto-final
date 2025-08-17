# tmdb_client.py
import requests
from config import API_KEY


class TMDB_API_Client:
    def __init__(self):
        self.base_url = "https://api.themoviedb.org/3"
        self.api_key = API_KEY

    def get_popular_movies(self):
        url = f"{self.base_url}/movie/popular"
        params = {"api_key": self.api_key, "language": "es-ES"}
        response = requests.get(url, params=params)
        return response.json().get("results", [])

    def search_movies(self, query):
        url = f"{self.base_url}/search/movie"
        params = {"api_key": self.api_key, "query": query, "language": "es-ES"}
        response = requests.get(url, params=params)
        return response.json().get("results", [])

    def get_movie_details(self, movie_id):
        url = f"{self.base_url}/movie/{movie_id}"
        params = {
            "api_key": self.api_key,
            "language": "es-ES",
            "append_to_response": "credits"
        }
        response = requests.get(url, params=params)
        return response.json()

    def get_genres(self):
        url = f"{self.base_url}/genre/movie/list"
        params = {"api_key": self.api_key, "language": "es-ES"}
        response = requests.get(url, params=params)
        return response.json().get("genres", [])
