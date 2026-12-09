#using the same code set up from the ONF movies example
from flask import Flask, g, render_template, request, redirect, url_for
from database import MigraineDatabase
app= Flask('Migraine Diary', static_folder='static')
database = None

@app.before_request
def load_db():
    if database:
        g.db = database
    else:
        g.db = MigraineDatabase()

#page 1, all migraine episodes
@app.route("/")
def index():
    response = render_template('main.html', episodes=g.db.episodes())
    return response


 

if __name__ == "__main__":
    app.run(debug=True)


