from flask import Flask, render_template, request, flash, g, redirect, url_for
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from dbase import DBase
from flask_login import LoginManager, current_user, login_user, login_manager, login_required, logout_user
from userlogin import UserLogin
from flask import current_app as app


DATABASE = '/databases/kotokafe.db'
DEBUG = True
SECRET_KEY = os.urandom(64).hex()

dbase=None

app = Flask(__name__)
app.config.from_object(__name__)
app.config.update(dict(DATABASE=os.path.join(app.root_path, 'databases/kotokafe.db')))


@app.before_request
def before_request():
    global dbase
    db = get_db()
    dbase = DBase(db)

login = LoginManager(app)


@app.login_manager.user_loader
def load_user(user_id):
    return UserLogin().fromDB(user_id, dbase)


# --- Другие страницы --- #

@app.route("/home")
@app.route("/")
def index():
    return render_template("index.html")

@app.route('/cats')
def cats():
    return render_template("cats.html")


@app.route('/profile')
@login_required
def profile():
    return render_template("profile.html", title='Профиль')

@app.errorhandler(404)
def pageNotFound(error):
    return render_template("pageNotFound.html", title="Страница не найдена!"), 404

# --- Авторизация и регистрация --- #

@app.route("/login", methods=["POST", "GET"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('profile'))

    if request.method == "POST":
        print(request.form)
        user = dbase.getUserByEmail(request.form['email'])
        print(user)
        if user and check_password_hash(user['password'], request.form['password']):
            userlogin = UserLogin().create(user)
            login_user(userlogin)
            return redirect(url_for('profile'))
        
        flash('Неверная пара логин/пароль', category='error')

    return render_template("login.html", title='Авторизация')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/registration', methods=["POST", "GET"])
def registration():

    if request.method == "POST":
        if len(request.form['password']) < 6:
            flash('Пароль не должен быть меньше 6 символов!', category='error')

        elif request.form['password'] != request.form['repeat-password']:
            flash("Пароли не совпадают! Повторите попытку.", category="error")
        
        else: 
            hash = generate_password_hash(request.form['password'])
            result = dbase.addUser(request.form['name'], request.form['email'], hash)
            if result == True:
                flash('Регистрация прошла успешно!', category='success') 
                return redirect(url_for('login'))

    return render_template("register.html", title='Регистрация')


# --- Базы данных --- #

def connect_db():
    connection = sqlite3.connect(app.config["DATABASE"])
    connection.row_factory = sqlite3.Row
    return connection


def create_db():
    db = sqlite3.connect(app.config["DATABASE"])
    # db.row_factory = sqlite3.Row
    with app.open_resource('sq_db.sql', mode='r') as f:
        db.cursor().executescript(f.read())
    db.commit()
    db.close()


def get_db():
    if not hasattr(g,'link_db'):
        g.link_db = connect_db()
    return g.link_db


@app.teardown_appcontext
def close_db(error):
    if hasattr(g,'link_db'):
        g.link_db.close()



if __name__ == "__main__":
    create_db()
    app.run(debug=True)