# Запустите: python manage.py shell
from django.contrib.auth.models import User
from post.models import Post, Comment
from user.models import Profile
from django.utils import timezone

# Создание пользователей
users_data = [
    {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123'},
    {'username': 'john_doe', 'email': 'john@example.com', 'password': 'john123'},
    {'username': 'python_lover', 'email': 'python@example.com', 'password': 'python123'},
    {'username': 'dev_newbie', 'email': 'newbie@example.com', 'password': 'newbie123'},
    {'username': 'senior_dev', 'email': 'senior@example.com', 'password': 'senior123'},
    {'username': 'cloud_engineer', 'email': 'cloud@example.com', 'password': 'cloud123'},
    {'username': 'devops_master', 'email': 'devops@example.com', 'password': 'devops123'},
    {'username': 'tester_pro', 'email': 'tester@example.com', 'password': 'tester123'},
    {'username': 'github_fan', 'email': 'github@example.com', 'password': 'github123'},
    {'username': 'docker_fan', 'email': 'docker@example.com', 'password': 'docker123'},
    {'username': 'testing_enthusiast', 'email': 'testing@example.com', 'password': 'testing123'},
    {'username': 'security_expert', 'email': 'security@example.com', 'password': 'security123'},
]

created_users = {}
for data in users_data:
    user, created = User.objects.get_or_create(
        username=data['username'],
        defaults={'email': data['email']}
    )
    if created:
        user.set_password(data['password'])
        user.save()
        Profile.objects.create(user=user, bio='', pfp='placeholder.jpg')
    created_users[user.username] = user

# Создание тредов
posts = [
    Post.objects.create(
        author=created_users['admin'],
        post_header='Обсуждение новых технологий в веб-разработке',
        post_text='Приветствую всех! Давайте обсудим современные технологии, которые меняют подход к созданию веб-приложений. Какие инструменты вы используете в своих проектах? Какие направления считаете наиболее перспективными?',
        pub_date=timezone.now()
    ),
    Post.objects.create(
        author=created_users['devops_master'],
        post_header='Лучшие практики CI/CD и автоматизация тестирования',
        post_text='Коллеги, поделитесь опытом настройки CI/CD пайплайнов. Какие инструменты используете? Как организовать тестирование, чтобы оно было быстрым, но при этом покрывало критический функционал?',
        pub_date=timezone.now()
    ),
]

# Комментарии к первому треду (posts[0])
comments_tread1 = [
    {'author': 'john_doe', 'text': 'Лично я в последнее время активно использую HTMX вместе с Django. Это позволяет писать интерактивные интерфейсы без сложного фронтенда. Очень удобно для небольших проектов. Ещё пробовал Alpine.js для реактивности — тоже неплохо.'},
    {'author': 'python_lover', 'text': 'FastAPI набирает огромную популярность! Асинхронность из коробки, автодокументация Swagger, типизация. Для микросервисов это просто идеальный вариант. У нас на проекте перешли с Flask на FastAPI — производительность выросла в разы.'},
    {'author': 'dev_newbie', 'text': 'А как насчет WebAssembly? Слышал, что скоро можно будет запускать сложные приложения прямо в браузере на любом языке. Пробовал компилировать Rust в WASM — работает очень быстро. Думаю, это будущее веб-разработки.'},
    {'author': 'senior_dev', 'text': 'Не стоит забывать про базы данных. PostgreSQL с его JSONB, полнотекстовым поиском и расширениями типа PostGIS становится стандартом де-факто. А ещё появился SurrealDB — интересный гибрид SQL и NoSQL. Кто-то пробовал?'},
    {'author': 'cloud_engineer', 'text': 'Активно изучаю Kubernetes и serverless архитектуры. AWS Lambda, Google Cloud Run — это позволяет масштабироваться практически бесконечно и платить только за реальное использование. Но сложность в деплое возрастает. Docker Compose для небольших проектов остаётся золотым стандартом.'},
]

for comment in comments_tread1:
    Comment.objects.create(
        author=created_users[comment['author']],
        post=posts[0],
        comment_text=comment['text'],
        pub_date=timezone.now()
    )

# Комментарии ко второму треду (posts[1])
comments_tread2 = [
    {'author': 'tester_pro', 'text': 'У нас настроен GitLab CI. Пайплайн включает: линтеры (flake8, black), unit-тесты (pytest), интеграционные тесты с тестовой базой, сборку Docker образа и деплой на staging. Весь процесс занимает около 10 минут. Ключевой момент — параллельный запуск тестов, это сильно ускоряет.'},
    {'author': 'github_fan', 'text': 'Использую GitHub Actions. Бесплатно для открытых репозиториев, легко настраивается. Особенно нравится матричный запуск тестов на разных версиях Python и зависимостях. Плюс можно добавлять security scanning с помощью CodeQL — бесплатно и эффективно.'},
    {'author': 'docker_fan', 'text': 'Внедрил в команде подход с multi-stage Dockerfile для CI. На этапе сборки используем слой с dev-зависимостями для тестов, а в продакшн попадает только слой с минимальными зависимостями. Это уменьшает размер образа с 1.2 ГБ до 180 МБ. Деплой стал быстрее на 70%.'},
    {'author': 'testing_enthusiast', 'text': 'Добавьте к этому ещё snapshot-тестирование для API (pytest-snapshot) и визуальное тестирование интерфейса (Playwright). Мы ловим много багов на этапе CI, которые unit-тесты не покрывают. Особенно помогает при рефакторинге — сразу видно, где изменился вывод API.'},
    {'author': 'security_expert', 'text': 'Не забывайте про безопасность в пайплайне. Добавьте SAST (статический анализ кода) и SCA (анализ зависимостей). У нас в CI автоматически проверяются зависимости на уязвимости (pip-audit, safety), а также секреты не должны попадать в логи. Важно: никогда не храните секреты в репозитории, используйте GitHub Secrets или GitLab Variables.'},
]

for comment in comments_tread2:
    Comment.objects.create(
        author=created_users[comment['author']],
        post=posts[1],
        comment_text=comment['text'],
        pub_date=timezone.now()
    )

print(f"Создано {len(posts)} тредов и {len(comments_tread1) + len(comments_tread2)} комментариев")