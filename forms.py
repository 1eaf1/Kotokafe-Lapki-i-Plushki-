from flask_wtf import FlaskForm
from wtforms import DateField, FileField, IntegerField, SelectField, StringField, PasswordField, BooleanField, SubmitField, TimeField, ValidationError, TextAreaField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Disabled, NumberRange
from app import db
import sqlalchemy as sa

from app.models import User

class LoginForm(FlaskForm):
    email = StringField('Почта:', validators=[DataRequired(message='Поле не должно быть пустым!'), Email(message='Неверный формат почты!')])
    password = PasswordField('Пароль:', validators=[DataRequired(message='Поле не должно быть пустым!'), Length(min=6, message='Пароль должен быть не менее 6 символов!')])
    rememberMe = BooleanField('Запомнить меня', default=False)
    submit = SubmitField('Войти')

class RegisterForm(FlaskForm):
    username = StringField('Ваше имя:', validators=[DataRequired(message='Поле не должно быть пустым!'), Length(max=128, message='Максимально допустимое число символов - 128')])
    email = StringField('Ваш e-mail:', validators=[DataRequired(message='Поле не должно быть пустым!'), Email(message='Неверный формат почты!')])
    password = PasswordField('Придумайте пароль:', validators=[DataRequired(message='Поле не должно быть пустым!'), Length(min=6, message='Пароль должен быть не менее 6 символов!')])
    passwordRepeat = PasswordField('Повторите пароль:', validators=[EqualTo('password', message='Пароли не совпадают!')])
    submit = SubmitField('Зарегистрироваться')

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(User.username == username.data))
        if user is not None:
            raise ValidationError("Данное имя пользователя уже существует!")
        
    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user is not None:
            raise ValidationError("Данная почта уже зарегистрирована!")
        

class CatsModalForm(FlaskForm):
    title = StringField('Имя:', validators=[DataRequired(message='Поле не должно быть пустым!'), Length(max=250)])
    body = TextAreaField('Описание:', validators=[DataRequired(message='Поле не должно быть пустым!')])
    file = FileField('file')
    submit = SubmitField('Создать')


class UserForm(FlaskForm):
    status = SelectField('Статус пользователя:', choices=[('user', 'Пользователь'), ('admin', 'Администратор')], validators=[DataRequired(message='Выберите роль!')])


class EditProfile(FlaskForm):
    username = StringField('Имя:', validators=[DataRequired(message='Поле не должно быть пустым!'), Length(max=128, message='Максимально допустимое число символов - 128')])
    email = StringField('e-mail:', validators=[DataRequired(message='Поле не должно быть пустым!'), Email(message='Неверный формат почты!')])
    password = PasswordField('Новый пароль:', validators=[DataRequired(), Length(min=6, message='Пароль должен быть не менее 6 символов!')])
    passwordRepeat = PasswordField('Повторите пароль:', validators=[DataRequired(),EqualTo('password', message='Пароли не совпадают!')])
    file = FileField('file')
    submit = SubmitField('Сохранить')


class VisitForm(FlaskForm):
    day = DateField('Выберите день посещения:', format='%Y-%m-%d', validators=[DataRequired()])
    start_time = TimeField('Выберите время посещения:', format='%H:%M', validators=[DataRequired()], render_kw={'min':'09:00', 'max':'21:00'})
    hours = IntegerField('Выберите необходимое количество часов', default=1, validators=[DataRequired(), NumberRange(min=1, max=12)])
    submit = SubmitField('Забронировать')
