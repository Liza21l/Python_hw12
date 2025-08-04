from flask import Flask, render_template, abort, redirect, url_for
import random

app = Flask(__name__)

movies = {
    1: {"title": "Inception", "description": "A mind-bending thriller by Christopher Nolan."},
    2: {"title": "The Matrix", "description": "A hacker discovers reality is a simulation."},
    3: {"title": "Interstellar", "description": "Explorers travel through a wormhole in space."},
    4: {"title": "Parasite", "description": "A dark comedy about class struggle in South Korea."},
    5: {"title": "The Godfather", "description": "A mafia family's rise and fall."}
}

@app.route('/')
def home2():
    return render_template('home2.html', movies=movies)

@app.route('/movie/<int:id>')
def movie(id):
    if id in movies:
        return render_template('movie.html', movie=movies[id])
    else:
        abort(404)

@app.route('/random')
def random_movie():
    random_id = random.choice(list(movies.keys()))
    return redirect(url_for('movie', id=random_id))

if __name__ == '__main__':
    app.run(debug=True)
