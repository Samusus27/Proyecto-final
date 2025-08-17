
from flask import Flask, render_template, request
from tmdb_client import TMDB_API_Client
from models import Movie

app = Flask(__name__)
client = TMDB_API_Client()


@app.route("/")
def index():
    movies_json = client.get_popular_movies()
    movies = [Movie(m) for m in movies_json]
    return render_template("index.html", movies=movies)


@app.route("/search")
def search():
    query = request.args.get("q", "")
    if query:
        results_json = client.search_movies(query)
        results = [Movie(m) for m in results_json]
        return render_template("search_results.html", movies=results, query=query)
    return render_template("search_results.html", movies=[], query="")


@app.route("/movie/<int:movie_id>")
def movie_details(movie_id):
    data = client.get_movie_details(movie_id)
    movie = Movie(data)
    cast = data.get("credits", {}).get("cast", [])[:5]
    return render_template("movie_details.html", movie=movie, cast=cast)


if __name__ == "__main__":
    app.run(debug=True)
