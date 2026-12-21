from datetime import datetime

from peewee import (
    SqliteDatabase,
    Model,
    CharField,
    TextField,
    IntegerField,
    DateField,
    ForeignKeyField,
    FloatField,
    BooleanField,
    AutoField,
)
from num2words import num2words

db = SqliteDatabase('db.db')


class Subject(Model):
    '''Объект.'''
    territory = CharField()
    name = CharField(unique=True)
    local_address = TextField()
    cad = CharField(null=True) # сменить на обяз

    class Meta:
        database = db


class Part(Model):
    """Часть объекта (отдельно)"""
    area = IntegerField()
    subject = ForeignKeyField(model=Subject, backref='subject')
    name = CharField()
    occupied = BooleanField()

    class Meta:
        database = db


class Company(Model):
    """Компания"""
    inn = CharField(unique=True)
    
    ogrn = CharField()
    kpp = CharField()

    full_with_opf = TextField(unique=False)
    short_with_opf = TextField(unique=False)

    gen_name = CharField(unique=False)
    post = CharField(null=True)

    address = TextField(null=True)
    phone = CharField(null=True)
    email = CharField(null=True)

    r_s = CharField(null=True)
    c_s = CharField(null=True)

    class Meta:
        database = db

class Document(Model):
    """Для формирования документов"""
    contract_name = CharField()

    area = FloatField()

    money = FloatField()

    contract_date = DateField()
    expiration_date = DateField()

    subject = ForeignKeyField(model=Subject)
    company = ForeignKeyField(model=Company)

    class Meta:
        database = db


db.connect(reuse_if_open=True)
db.create_tables([Subject, Company, Document, Part])