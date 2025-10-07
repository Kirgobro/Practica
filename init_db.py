from connection import connect
from models import *


def init_database():
    mysql_db = connect()

    # Создаем таблицы
    tables = [Role, User, Category, Status, Ticket, KnowledgeBase]
    mysql_db.create_tables(tables)

    # Добавляем базовые данные
    if not Role.select().exists():
        roles = [
            {'name': 'Администратор'},
            {'name': 'Технический специалист'},
            {'name': 'Пользователь'}
        ]
        for role_data in roles:
            Role.create(**role_data)

    if not Category.select().exists():
        categories = [
            {'name': 'Программное обеспечение'},
            {'name': 'Оборудование'},
            {'name': 'Сеть'},
            {'name': 'Учетные записи'},
            {'name': 'Другое'}
        ]
        for cat_data in categories:
            Category.create(**cat_data)

    if not Status.select().exists():
        statuses = [
            {'name': 'Новый'},
            {'name': 'В работе'},
            {'name': 'Ожидание ответа'},
            {'name': 'Решено'},
            {'name': 'Закрыто'}
        ]
        for status_data in statuses:
            Status.create(**status_data)

    if not User.select().exists():
        admin_role = Role.get(Role.name == 'Администратор')
        User.create(
            login='admin',
            password='1111',
            role=admin_role,
            full_name='Администратор системы'
        )

    print("База данных успешно инициализирована!")


if __name__ == '__main__':
    init_database()