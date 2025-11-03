import os
basedir = os.path.abspath(os.path.dirname(__file__))
upload_dir = os.path.abspath(os.path.join('app','static','uploads'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or "03388043e3fa506d24fb2c1207bda06926ffd42e"
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir,'kotokafe.db')
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or upload_dir
    CATS_PER_PAGE = 6
    # ALLOWED_EXTENSIONS = {'jpg', 'png'}

