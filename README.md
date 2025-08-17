# CMS Backend

Backend API для CMS системы на FastAPI с PostgreSQL.

## Технологии

- **FastAPI** - современный веб-фреймворк для создания API
- **PostgreSQL** - реляционная база данных
- **SQLAlchemy** - ORM для работы с базой данных
- **Alembic** - управление миграциями
- **Pydantic** - валидация данных

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/LankiSer/cms_backend.git
cd cms_backend
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

5. Создайте файл `.env` с настройками:
```env
DATABASE_URL=postgresql+asyncpg://postgres:root@localhost:5432/cms
SECRET_KEY=your_secret_key
```

6. Запустите миграции:
```bash
alembic upgrade head
```

7. Запустите приложение:
```bash
python run.py
```

## API Endpoints

- `GET /` - главная страница
- `GET /health` - проверка состояния
- `POST /api/v1/auth/register` - регистрация пользователя

## Документация API

После запуска приложения документация доступна по адресу:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
