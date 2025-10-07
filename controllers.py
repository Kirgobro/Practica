from models import *
from datetime import datetime


class UserController:
    @staticmethod
    def get():
        return Users.select()

    @staticmethod
    def show_login(username):
        return Users.get_or_none(Users.username == username)

    @staticmethod
    def auth(username, password):
        user = UserController.show_login(username)
        if user and user.password_hash == password:
            return user
        return None


class TicketController:
    @staticmethod
    def get():
        # Простой запрос без JOIN для начала
        return Tickets.select().order_by(Tickets.created_at.desc())

    @staticmethod
    def get_with_details():
        # Ручное объединение таблиц
        tickets = Tickets.select().order_by(Tickets.created_at.desc())
        result = []

        for ticket in tickets:
            # Получаем связанные данные
            user = Users.get_or_none(Users.id == ticket.user_id)
            category = Categories.get_or_none(Categories.id == ticket.category_id)
            status = Statuses.get_or_none(Statuses.id == ticket.status_id)

            ticket_data = {
                'id': ticket.id,
                'title': ticket.title,
                'description': ticket.description,
                'priority': ticket.priority,
                'created_at': ticket.created_at,
                'user_name': user.username if user else 'Неизвестно',
                'category_name': category.name if category else 'Неизвестно',
                'status_name': status.name if status else 'Неизвестно'
            }
            result.append(ticket_data)

        return result

    @staticmethod
    def get_by_user(user_id):
        tickets = Tickets.select().where(Tickets.user_id == user_id).order_by(Tickets.created_at.desc())
        result = []

        for ticket in tickets:
            category = Categories.get_or_none(Categories.id == ticket.category_id)
            status = Statuses.get_or_none(Statuses.id == ticket.status_id)

            ticket_data = {
                'id': ticket.id,
                'title': ticket.title,
                'description': ticket.description,
                'priority': ticket.priority,
                'created_at': ticket.created_at,
                'category_name': category.name if category else 'Неизвестно',
                'status_name': status.name if status else 'Неизвестно'
            }
            result.append(ticket_data)

        return result

    @staticmethod
    def add(title, description, user_id, category_id, priority="Средний"):
        # Находим статус "Новый"
        new_status = Statuses.get(Statuses.name == 'Новый')

        Tickets.create(
            title=title,
            description=description,
            user_id=user_id,
            category_id=category_id,
            status_id=new_status.id,
            priority=priority,
            created_at=datetime.now()
        )


class KnowledgeBaseController:
    @staticmethod
    def get():
        articles = KnowledgeBase.select().order_by(KnowledgeBase.created_at.desc())
        result = []

        for article in articles:
            category = Categories.get_or_none(Categories.id == article.category_id)

            article_data = {
                'id': article.id,
                'title': article.title,
                'content': article.content,
                'created_at': article.created_at,
                'category_name': category.name if category else 'Неизвестно'
            }
            result.append(article_data)

        return result


class CategoryController:
    @staticmethod
    def get():
        return Categories.select().order_by(Categories.name)


class StatusController:
    @staticmethod
    def get():
        return Statuses.select()