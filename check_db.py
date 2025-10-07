from connection import connect
from models import *


def check_tables():
    mysql_db = connect()

    try:
        mysql_db.connect()
        print("✅ Успешное подключение к БД")

        # Проверяем существование таблиц
        tables = ['Users', 'Roles', 'Tickets', 'Categories', 'Statuses', 'KnowledgeBase']

        for table in tables:
            try:
                mysql_db.execute_sql(f"SELECT 1 FROM {table} LIMIT 1")
                print(f"✅ Таблица {table} существует")
            except Exception as e:
                print(f"❌ Таблица {table} не существует: {e}")

    except Exception as e:
        print(f"❌ Ошибка подключения к БД: {e}")
    finally:
        if not mysql_db.is_closed():
            mysql_db.close()


if __name__ == '__main__':
    check_tables()