from app import app
from flask import render_template


@app.errorhandler(404)
def pageNotFound(error):
    return render_template("pageNotFound.html", title="Страница не найдена!"), 404
