from transliterate import translit
from app import app, db
from app.models import Cat
import sqlalchemy as sa
from config import Config
from forms import CatsModalForm
from flask import flash, jsonify, render_template, redirect, abort, request, url_for
from flask_login import current_user
import os
from werkzeug.utils import secure_filename

@app.route('/edit_cats', methods=["GET", "POST"])
def edit_cats():
    if current_user.is_authenticated and current_user.status == 'admin':
        form = CatsModalForm()
        column = request.args.get('category')
        filter_by = request.args.get('sorting')
        if column == 'id' and filter_by == 'ascending':
            cats = db.session.scalars(sa.select(Cat)).all()
        elif column == 'id' and filter_by == 'descending':
            cats = db.session.scalars(sa.select(Cat).order_by(sa.desc(Cat.id)))
        elif column == 'name' and filter_by == 'ascending':
            cats = db.session.scalars(sa.select(Cat).order_by(Cat.title))
        elif column == 'name' and filter_by == 'descending':
            cats = db.session.scalars(sa.select(Cat).order_by(sa.desc(Cat.title)))
        elif column == 'body' and filter_by == 'ascending':
            cats = db.session.scalars(sa.select(Cat).order_by(Cat.body))
        elif column == 'body' and filter_by == 'descending':
            cats = db.session.scalars(sa.select(Cat).order_by(sa.desc(Cat.body)))
        else:
            cats = db.session.scalars(sa.select(Cat)).all()
        if current_user.is_authenticated and current_user.status == 'admin':
            if form.validate_on_submit():
                file = upload_file()
                if not request.files['file']:
                    # print(file.filename)
                    cat = Cat(title=form.title.data, body=form.body.data, user_id=current_user.id)
                else:
                    cat = Cat(title=form.title.data, body=form.body.data, user_id=current_user.id, image_name=os.path.join('static', 'uploads', file.filename))
                db.session.add(cat)
                db.session.commit()
                return redirect(url_for('edit_cats'))
        return render_template("edit_cats.html", title='Список котиков', cats=cats, form=form)
    else:
        return abort(404)

@app.route('/edit_cats/<cat_id>', methods=["DELETE"])
def delete_cat(cat_id):
    if (request.method == "DELETE"):
        if current_user.is_authenticated and current_user.status == "admin":
            cat = db.session.scalar(sa.select(Cat).where(Cat.id == cat_id))
            if cat is not None:
                db.session.delete(cat)
                db.session.commit()
                return jsonify({"result": "True"})
        else:
            return abort(404)
    return jsonify({"result": "False"})

@app.route('/edit_cats/<cat_id>', methods=["GET","PUT", "POST"])
def update_cat(cat_id):
    if request.method == "GET":
        return abort(404)
    if current_user.is_authenticated and current_user.status == "admin":
        if (request.method == "POST"):
            file = upload_file()
        if (request.method == "PUT"):
            json = request.get_json()
            print(json)
            cat = db.session.scalar(sa.select(Cat).where(Cat.id == cat_id))
            if cat is not None:
                cat.title = json['title']
                cat.body = json['body']
                # if 'http://127.0.0.1:5000' in cat.image_name:
                #     filename = cat.image_name.replace('http://127.0.0.1:5000/', '', 1)
                #     print(f'Название файла: {filename}')
                #     cat.image_name = filename
                if 'static\images\icons\koshka.jpg' in json['image_name']:
                    cat.image_name = os.path.join(json['image_name'])
                    db.session.add(cat)
                    db.session.commit()
                    return jsonify({"id": cat.id, "title": cat.title, "body": cat.body, "image_name": cat.image_name})
                if cat.image_name is not None:
                    if 'http_127.0.0.15000' in cat.image_name:
                        filename = cat.image_name.replace('http_127.0.0.15000_static_uploads_', '', 1)
                        print(f'Название файла: {filename}')
                        cat.image_name = filename
                    else:
                        cat.image_name = os.path.join('static', 'uploads', secure_filename(translit(json['image_name'].replace('C:\\fakepath\\', ''), language_code="ru", reversed=True)))
                    db.session.add(cat)
                    db.session.commit()
                    return jsonify({"id": cat.id, "title": cat.title, "body": cat.body, "image_name": cat.image_name})
                else:
                    cat.image_name = os.path.join('static', 'uploads', secure_filename(translit(json['image_name'], language_code="ru", reversed=True)))
                    db.session.add(cat)
                    db.session.commit()
                    return jsonify({"id": cat.id, "title": cat.title, "body": cat.body, "image_name": cat.image_name})
        return jsonify({"result": True})
    else:
        return abort(404)

    #     if current_user.is_authenticated and current_user.status == "admin":
    #         cat = db.session.scalar(sa.select(Cat).where(Cat.id == cat_id))
    #         file = upload_file()
    #         cat = Cat(title='ААААА', body=, user_id=current_user.id)
    #         db.session.add(cat)
    #         db.session.commit()
    #         return redirect(url_for('edit_cats'))
    # return redirect(url_for('edit_cats'))

def upload_file():
    if 'file' not in request.files:
        flash('Файл не выбран.', category='error')
        return None
    file = request.files['file']
    if file.filename == '':
        flash('Файл не выбран.', category='error')
        return None
    if file:
        translit_filename = translit(file.filename, 'ru', reversed=True)
        file.filename = translit_filename
        filename = secure_filename(translit_filename)
        file.filename = filename
        file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
        return file
    return None