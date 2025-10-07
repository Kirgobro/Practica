from peewee import *
from connection import connect

mysql_db = connect()

class BaseModel(Model):
    class Meta:
        database = mysql_db

# Модели с точными именами полей из вашего SQL дампа
class Roles(BaseModel):
    id = PrimaryKeyField()
    name = CharField()

    class Meta:
        table_name = 'Roles'

class Users(BaseModel):
    id = PrimaryKeyField()
    username = CharField()
    password_hash = CharField()
    email = CharField()
    role_id = IntegerField()  # Просто IntegerField вместо ForeignKey для упрощения
    full_name = CharField()
    created_at = DateTimeField()

    class Meta:
        table_name = 'Users'

class Categories(BaseModel):
    id = PrimaryKeyField()
    name = CharField()

    class Meta:
        table_name = 'Categories'

class Statuses(BaseModel):
    id = PrimaryKeyField()
    name = CharField()

    class Meta:
        table_name = 'Statuses'

class Tickets(BaseModel):
    id = PrimaryKeyField()
    title = CharField()
    description = TextField()
    user_id = IntegerField()  # IntegerField вместо ForeignKey
    assigned_to = IntegerField(null=True)  # IntegerField вместо ForeignKey
    category_id = IntegerField()  # IntegerField вместо ForeignKey
    status_id = IntegerField()  # IntegerField вместо ForeignKey
    priority = CharField()
    created_at = DateTimeField()

    class Meta:
        table_name = 'Tickets'

class KnowledgeBase(BaseModel):
    id = PrimaryKeyField()
    title = CharField()
    content = TextField()
    category_id = IntegerField()  # IntegerField вместо ForeignKey
    created_at = DateTimeField()

    class Meta:
        table_name = 'KnowledgeBase'

class Articles(BaseModel):
    id = PrimaryKeyField()
    knowledge_base_id = IntegerField()  # IntegerField вместо ForeignKey
    title = CharField()
    content = TextField()
    created_at = DateTimeField()

    class Meta:
        table_name = 'Articles'

class Comments(BaseModel):
    id = PrimaryKeyField()
    ticket_id = IntegerField()  # IntegerField вместо ForeignKey
    user_id = IntegerField()  # IntegerField вместо ForeignKey
    comment = TextField()
    created_at = DateTimeField()

    class Meta:
        table_name = 'Comments'