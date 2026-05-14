from peewee import *

db = SqliteDatabase('usuarios.bd')

class usuario(Model):
    nome = CharField()
    email = CharField()
    senha = CharField()

    class Meta:
        database = db

db.connect()
db.create_tables([usuario])
