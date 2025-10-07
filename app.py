from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import *
from controllers import *

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'


@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = UserController.auth(request.form['username'], request.form['password'])
        if user:
            # Получаем название роли
            role = Roles.get_or_none(Roles.id == user.role_id)
            role_name = role.name if role else 'Пользователь'

            session.update({
                'user_id': user.id,
                'username': user.username,
                'role': role_name,
                'full_name': user.full_name
            })
            return redirect(url_for('dashboard'))
        flash('Неверный логин или пароль', 'error')
    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Статистика из реальной БД
    try:
        total_tickets = Tickets.select().count()
        new_tickets = Tickets.select().join(Statuses, on=(Tickets.status_id == Statuses.id)).where(
            Statuses.name == 'Новый').count()
        in_progress_tickets = Tickets.select().join(Statuses, on=(Tickets.status_id == Statuses.id)).where(
            Statuses.name == 'В работе').count()
        user_tickets = Tickets.select().where(Tickets.user_id == session['user_id']).count()

        stats = {
            'total': total_tickets,
            'new': new_tickets,
            'in_progress': in_progress_tickets,
            'user_tickets': user_tickets
        }
    except Exception as e:
        print(f"Ошибка получения статистики: {e}")
        stats = {'total': 0, 'new': 0, 'in_progress': 0, 'user_tickets': 0}

    return render_template('dashboard.html', stats=stats)


@app.route('/tickets')
def tickets():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:
        # Получаем реальные заявки из БД
        if session['role'] in ['Администратор', 'Менеджер']:
            tickets_list = TicketController.get_with_details()
        else:
            tickets_list = TicketController.get_by_user(session['user_id'])
    except Exception as e:
        print(f"Ошибка получения заявок: {e}")
        tickets_list = []

    return render_template('tickets.html', tickets=tickets_list)


@app.route('/create_ticket', methods=['GET', 'POST'])
def create_ticket():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        try:
            TicketController.add(
                request.form['title'],
                request.form['description'],
                session['user_id'],
                request.form['category_id'],
                request.form.get('priority', 'Средний')
            )
            flash('Заявка успешно создана!', 'success')
            return redirect(url_for('tickets'))
        except Exception as e:
            flash(f'Ошибка создания заявки: {e}', 'error')

    try:
        categories = CategoryController.get()
    except Exception as e:
        print(f"Ошибка получения категорий: {e}")
        categories = []

    return render_template('create_ticket.html', categories=categories)


@app.route('/knowledge_base')
def knowledge_base():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    try:
        # Получаем реальные данные из БД
        articles = KnowledgeBaseController.get()
    except Exception as e:
        print(f"Ошибка получения базы знаний: {e}")
        articles = []

    return render_template('knowledge_base.html', articles=articles)


@app.route('/admin_panel')
def admin_panel():
    if 'user_id' not in session or session['role'] != 'Администратор':
        flash('Доступ запрещен', 'error')
        return redirect(url_for('dashboard'))

    try:
        # Получаем реальных пользователей из БД
        users = Users.select().order_by(Users.username)

        # Добавляем названия ролей
        users_with_roles = []
        for user in users:
            role = Roles.get_or_none(Roles.id == user.role_id)
            user_data = {
                'id': user.id,
                'username': user.username,
                'full_name': user.full_name,
                'email': user.email,
                'role_name': role.name if role else 'Неизвестно',
                'created_at': user.created_at
            }
            users_with_roles.append(user_data)

        # Статистика для админ панели
        total_users = Users.select().count()
        total_tickets = Tickets.select().count()
    except Exception as e:
        print(f"Ошибка получения данных для админ панели: {e}")
        users_with_roles = []
        total_users = 0
        total_tickets = 0

    return render_template('admin_panel.html',
                           users=users_with_roles,
                           total_users=total_users,
                           total_tickets=total_tickets)


@app.route('/logout')
def logout():
    session.clear()
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)