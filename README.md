# Ask Me

## Запуск проекта

Создать файл конфигурации:

```bash
cp .env.example .env.docker
```

Запустить контейнеры:

```bash
docker compose up -d --build
```

Применить миграции:

```bash
docker compose exec web python manage.py migrate
```

Создать суперпользователя:

```bash
docker compose exec web python manage.py createsuperuser
```

Заполнить базу тестовыми данными:

```bash
docker compose exec web python manage.py fill_db 100
```

## Адреса сервисов

- Сайт: http://localhost:8000/
- Админка: http://localhost:8000/admin/
- MailDev: http://localhost:1080/
- Centrifugo Health: http://localhost:8001/health

## Функциональность

- Регистрация, авторизация и редактирование профиля.
- Создание вопросов и ответов.
- Лайки, дизлайки и выбор правильного ответа.
- Пагинация и фильтрация по тегам.
- Кеширование популярных тегов и лучших пользователей.
- Обновление списка ответов без перезагрузки страницы.
- Email-уведомления о новых ответах.
- Полнотекстовый поиск PostgreSQL с GIN-индексом и поисковыми подсказками.
- Debounce поисковых запросов — 350 мс.

## Остановка проекта

```bash
docker compose down
```

Данные PostgreSQL сохраняются в Docker volume.