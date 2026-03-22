## django task marketplace
маркетплейс задач с адаптивным интерфейсом на Bootstrap. Проект позволяет пользователям создавать задачи, находить исполнителей и управлять процессом выполнения.

## Основные функции:
 - создание и удаление задач
 - система бюджетов
 - отслеживание статусов: "Поиск исполнителя", "В работе", "Выполнено"
 - полностью адаптивный дизайн (Mobile Friendly)

## как запустить локально
 1. клонируйте репозиторий:
    git clone [https://github.com/lorer11/django-task-marketplace.git](https://github.com/lorer11/django-task-marketplace.git)
    
 2. создайте и активируйте виртуальное окружение:
    python -m venv venv
    source venv/bin/activate - для mac/linux
    venv\Scripts\activate - для windows
    pip install django
    
 3. выполните миграции и запустите сервер:
    python manage.py migrate
    python manage.py runserver
