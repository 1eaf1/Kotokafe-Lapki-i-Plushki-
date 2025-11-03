from datetime import date, datetime, time, timezone
from typing import Optional

from flask import current_app
from app import db, loginManager
import sqlalchemy as sa
import sqlalchemy.orm as so
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from config import Config

class User(db.Model, UserMixin):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(128), index=True)
    email: so.Mapped[str] = so.mapped_column(index=True, unique=True)
    password: so.Mapped[str]
    avatar: so.Mapped[Optional[str]] = so.mapped_column(default='static\\images\\icons\\koshka.jpg')
    status: so.Mapped[str] = so.mapped_column(default='user')
    posts: so.WriteOnlyMapped['Post'] = so.relationship(back_populates='author', passive_deletes=True)
    cats: so.WriteOnlyMapped['Cat'] = so.relationship(back_populates='author', passive_deletes=True)

    def __repr__(self):
        return f'Пользователи: {self.username}'
    
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    
    @loginManager.user_loader
    def load_user(id):
        return db.session.get(User, int(id))
    
        
    
class Post(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(250), index=True)
    body: so.Mapped[str] = so.mapped_column()
    timestamp: so.Mapped[datetime] = so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    author: so.Mapped[User] = so.relationship(back_populates='posts')

    def __repr__(self):
        return f'Посты: [{self.title}, {self.body}]'


class Cat(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(250), index=True)
    body: so.Mapped[str] = so.mapped_column(index=True)
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    image_name: so.Mapped[Optional[str]] = so.mapped_column(default='static\\images\\icons\\koshka.jpg')
    author: so.Mapped[User] = so.relationship(back_populates='cats')

    def __repr__(self):
        return f'Коты: [{self.title}]' 
    
    def set_image(self, image_name):
        self.image_name = os.path.join(current_app.static_url_path, "uploads", image_name)



class Visit(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    day: so.Mapped[date] = so.mapped_column(sa.Date)
    start_time: so.Mapped[time] = so.mapped_column(sa.Time)
    hours: so.Mapped[int] = so.mapped_column(default=1)
    costs: so.Mapped[int] = so.mapped_column(default=500)