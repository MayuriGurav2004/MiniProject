import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'smart_trip_secret_2024_@#$'
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = ''
    MYSQL_DB = 'smart_trip_db'
    MYSQL_CURSORCLASS = 'DictCursor'
