"""Настройка подключения к MS SQL Server"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

# КОНФИГУРАЦИЯ ДЛЯ ЛОКАЛЬНОГО SQL SERVER (Windows аутентификация)
DB_CONFIG = {
    "server": "localhost\\SQLEXPRESS",     # локальный сервер
    "database": "BookingServiceDB",         # имя базы данных
    "driver": "ODBC Driver 17 for SQL Server",
    "trusted_connection": "yes"             # Windows аутентификация
}

def get_connection_string():
    """Формирует строку подключения"""
    return (
        f"mssql+pyodbc://@{DB_CONFIG['server']}/{DB_CONFIG['database']}"
        f"?driver={DB_CONFIG['driver']}&trusted_connection={DB_CONFIG['trusted_connection']}"
    )

def get_engine():
    """Создает движок SQLAlchemy"""
    engine = create_engine(get_connection_string(), echo=False)
    return engine

def get_session():
    """Создает сессию для работы с БД"""
    Session = sessionmaker(bind=get_engine())
    return Session()

def init_db():
    """Создает таблицы в БД"""
    engine = get_engine()
    Base.metadata.create_all(engine)
    print("База данных успешно инициализирована")