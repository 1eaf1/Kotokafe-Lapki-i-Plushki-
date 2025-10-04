import sqlite3

from flask import flash


class DBase:
    def __init__(self, db):
        self.__db = db
        self.__cur = db.cursor()

    def addUser(self, name, email, hashPassword):
        try:
            self.__cur.execute(f"SELECT COUNT() as `count` FROM users WHERE email LIKE '{email}'")
            result = self.__cur.fetchone()
            if result['count'] > 0:
                flash('Пользователь с таким email уже существует', category='error')
                return False
            self.__cur.execute(f"INSERT INTO users VALUES(NULL, ?, ?, ?, ?)", (name, email, hashPassword, 'user'))
            self.__db.commit()
        except sqlite3.Error as e:
            print('Ошибка добавления пользователя в БД ' + str(e))
            return False
        return True
        
    def getUser(self, user_id):
        try:
            self.__cur.execute(f"SELECT * FROM users WHERE id = {str(user_id)} LIMIT 1")
            result = self.__cur.fetchone()
            if not result:
                return False

            return result
        except sqlite3.Error as e:
            print("Ошибка получения данных getUser" + str(e))
        
        return False
    
    def getUserByEmail(self, email):
        try:
            self.__cur.execute("SELECT * FROM users WHERE email = ? LIMIT 1", [email])
            result = self.__cur.fetchone()
            if not result:
                return False
            
            return result
        except sqlite3.Error as e:
            print("Ошибка получения данных из БД getUserByEmail" + str(e))

        return False