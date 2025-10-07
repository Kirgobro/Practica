from peewee import MySQLDatabase

def connect():
    return MySQLDatabase(
        'ZveD1234_Support',
        user='ZveD1234_Support',
        password='123456789',
        host='10.11.13.118',
        port=3306
    )