from datetime import datetime, timedelta
import os
from urllib.parse import urlsplit
from flask import flash, jsonify, redirect, render_template, request, url_for, send_from_directory, abort
from transliterate import translit
# from flask_login import login_required
from app import app, db
from config import Config
from forms import EditProfile, LoginForm, RegisterForm, CatsModalForm, UserForm, VisitForm
from flask_login import current_user, login_required, login_user, logout_user
import sqlalchemy as sa
from app.models import User, Cat, Visit
from werkzeug.security import generate_password_hash
from werkzeug.utils import secure_filename

@app.route("/home")
@app.route("/")
def index():
    return render_template("index.html")
    # return 'Hello, World!'


@app.route('/users', methods=['GET', 'POST'])
def users():
    if request.method == 'POST':
        return redirect(url_for('users'))
    if current_user.is_authenticated and current_user.status == "admin":
        form = UserForm()
        column = request.args.get('category')
        filter_by = request.args.get('sorting')
        if column == 'id' and filter_by == 'ascending':
            users = db.session.scalars(sa.select(User)).all()
        elif column == 'id' and filter_by == 'descending':
            users = db.session.scalars(sa.select(User).order_by(sa.desc(User.id)))
        elif column == 'name' and filter_by == 'ascending':
            users = db.session.scalars(sa.select(User).order_by(User.username))
        elif column == 'name' and filter_by == 'descending':
            users = db.session.scalars(sa.select(User).order_by(sa.desc(User.username)))
        elif column == 'email' and filter_by == 'ascending':
            users = db.session.scalars(sa.select(User).order_by(User.email))
        elif column == 'email' and filter_by == 'descending':
            users = db.session.scalars(sa.select(User).order_by(sa.desc(User.email)))
        elif column == 'status' and filter_by == 'ascending':
            users = db.session.scalars(sa.select(User).order_by(User.status))
        elif column == 'status' and filter_by == 'descending':
            users = db.session.scalars(sa.select(User).order_by(sa.desc(User.status)))
        else:
            users = db.session.scalars(sa.select(User)).all()
        return render_template('users.html', title='Пользователи', users = users, form = form)
    return abort(404)

@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if request.method == "DELETE":
        if current_user.is_authenticated and current_user.status == 'admin':
            user = db.session.scalar(sa.select(User).where(User.id == user_id))
            if user is not None:
                if user.status == 'user':
                    db.session.query(Visit).filter(Visit.user_id == user.id).delete()
                    db.session.delete(user)
                    db.session.commit()
                    return jsonify({"result": True})
    return jsonify({"result": False})

@app.route('/users/<user_id>', methods=["GET", 'PUT', 'POST'])
def edit_user(user_id):
    if request.method == "GET":
        return abort(404)
    if request.method == "PUT":
        if current_user.is_authenticated and current_user.status == 'admin':
            user = db.session.scalar(sa.select(User).where(User.id == user_id))
            if user is not None and user.id != current_user.id and user.id != 1:
                print(current_user.id, user.id)
                json = request.get_json()
                print(json)
                user.status = json['status']
                db.session.add(user)
                db.session.commit()
                return jsonify({'result': True})
    return jsonify({"result": False})


@app.route('/cats')
def cats():
    search_array = []
    search = request.args.get('search')
    page = request.args.get('page', 1, type=int)
    if search == "":
        return redirect(url_for('cats'))
    if search is not None:
        cats = db.session.scalars(sa.select(Cat)).all()
        search_lower = search.lower()
        searched_cats = []
        for cat in cats:
            if (cat.title and search_lower in cat.title.lower()) or (cat.body and search_lower in cat.body.lower()):
                searched_cats.append(cat)
        # cats = db.session.scalars(sa.select(Cat).where(Cat.title.ilike(f"%{search}%") | Cat.body.ilike(f"%{search}%"))).all()
        return render_template("cats.html", cats=searched_cats, navigation=True)
    # cats = db.session.scalars(sa.select(Cat)).all()
    cats = db.paginate(sa.select(Cat), page=page, per_page=app.config['CATS_PER_PAGE'], error_out=False)
    if cats.has_next:
        next_page = url_for('cats', page=cats.next_num)
    else: 
        next_page = None
    if cats.has_prev:
        prev_page = url_for('cats', page=cats.prev_num)
    else:
        prev_page = None
    empty='По запросу ничего не найдено!'
    return render_template("cats.html", cats=cats.items, empty=empty, title='Зверюшки-плюшки', next_page=next_page, prev_page=prev_page, navigation=True)


@app.route('/cats/<cat_id>')
def cat(cat_id):
    cat = db.session.scalar(sa.select(Cat).where(Cat.id == cat_id))
    return render_template("cat.html", cat=cat, title=cat.title)


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = VisitForm()
    visits = db.session.scalars(sa.select(Visit).where(Visit.user_id == current_user.id)).all()
    if form.validate_on_submit():
        try:
            print(f'Начальное время: {form.start_time.data}')
            start_datetime = datetime.combine(form.day.data, form.start_time.data)
            hours = timedelta(hours=form.hours.data)
            end_time = start_datetime + hours
            print(f'Конечное время: {end_time}')

            start_limit = datetime.combine(form.day.data, datetime.strptime('09:00', '%H:%M').time())
            end_limit = datetime.combine(form.day.data, datetime.strptime('21:00', '%H:%M').time())

            print(start_limit)
            print(end_limit)
            if (end_time > end_limit) or (start_datetime < start_limit):
                flash('Неверно выбранное время!', category='error')
                return redirect(url_for('profile'))
            visit = Visit(user_id=current_user.id, day=form.day.data, start_time=form.start_time.data, hours=form.hours.data, costs=500*form.hours.data)
            print(f'{visit.id} {visit.user_id} {visit.day} {visit.start_time} {visit.hours} {visit.costs}')
            db.session.add(visit)
            db.session.commit()
            return redirect(url_for('profile'))
        except Exception as e:
            print('Ошибка' + str(e))
            raise e
    return render_template("profile.html", title='Профиль', form=form, visits=visits, navigation=True)


@app.route('/visits/<int:id>', methods=['GET'])
def visits(id):
    if current_user.is_authenticated and current_user.status == "admin":
        visits_of_user = db.session.scalars(sa.select(Visit).where(Visit.user_id == id)).all()
        user = db.session.scalar(sa.select(User).where(User.id == id))
        if user is None:
            return abort(404)
        return render_template('visits.html', user=user, visits = visits_of_user)
    else:
        return abort(404)

@app.route('/visit/<int:id>', methods=['GET','DELETE'])
def visit_delete(id):
    if current_user.is_authenticated and current_user.status == "admin":
        if request.method == 'GET':
            return abort(404)
        visit = db.session.get(Visit, int(id))
        db.session.delete(visit)
        db.session.commit()
        return jsonify({'result':True})
    return abort(404)


@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
    form = EditProfile()
    if request.method == "POST":
        print(request.data)
        user = db.session.get(User, int(current_user.id))
        user.username = form.username.data
        user.email = form.email.data
        if form.password.data:
            if (form.password.data == form.passwordRepeat.data):
                password = generate_password_hash(form.password.data)
                user.password = password
                db.session.add(user)
                db.session.commit()
                return redirect(url_for('edit_profile'))
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('edit_profile'))
    user = db.session.get(User, int(current_user.id))
    return render_template('edit_profile.html', title='Редактирование профиля', form = form, user = user)



@app.route("/login", methods=["POST", "GET"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('profile'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(sa.select(User).where(User.email == form.email.data))
        if user is None or user.check_password(form.password.data) is False:
            flash('Неверная почта пользователя или пароль!', category='error')
            return redirect(url_for('login'))
        login_user(user, remember=form.rememberMe.data)
        flash('Авторизация прошла успешно!', category='success')
        next_page = request.args.get('next')
        print(next_page)
        if not next_page or urlsplit(next_page).netloc != "":
            redirect(next_page)
        return redirect(url_for('profile'))

    return render_template("login.html", title='Авторизация', form=form)

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Вы вышли из аккаунта.", category='success')
    return redirect(url_for("login"))
    


@app.route("/registration", methods = ["POST", "GET"])
def registration():
    if current_user.is_authenticated:
        redirect(url_for('profile'))
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data, password = generate_password_hash(form.password.data))
        db.session.add(user)
        db.session.commit()
        flash('Регистрация прошла успешно!', category='success')
        return redirect(url_for('login'))

    return render_template("register.html", title='Регистрация', form=form)



# @app.route('/upload_admin', methods=['GET', 'POST'])
# def upload():
#     if request.method == "POST":
#         if 'file' not in request.files:
#             flash('Файл не выбран.', category='error')
#             return redirect(request.url)
#         file = request.files['file']
#         if file.filename == '':
#             flash('Файл не выбран.', category='error')
#             return redirect(request.url)
#         if file:
#             filename = secure_filename(file.filename)
#             file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
#             # return redirect(url_for('download_file', name=filename))
#     if current_user.is_anonymous:
#         abort(404)
#     if current_user.status == 'admin':
#         return '''
#         <!doctype html>
#         <title>Upload new File</title>
#         <h1>Upload new File</h1>
#         <form method=post enctype=multipart/form-data>
#         <input type=file name=file>
#         <input type=submit value=Upload>
#         </form>
#         '''
#     else:
#         abort(404)
