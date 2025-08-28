import os


#Configurar o SQlite
class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///alunos.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.urandow(24)