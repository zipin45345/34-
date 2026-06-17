"""Вспомогательные утилиты"""

import hashlib
import re
from datetime import datetime, timedelta

def hash_password(password: str) -> str:
    """Хеширует пароль"""
    return hashlib.sha256(password.encode()).hexdigest()

def validate_phone(phone: str) -> bool:
    """Проверяет корректность номера телефона"""
    pattern = r'^(\+7|8)?[\s\-]?\(?[0-9]{3}\)?[\s\-]?[0-9]{3}[\s\-]?[0-9]{2}[\s\-]?[0-9]{2}$'
    return re.match(pattern, phone) is not None

def generate_time_slots(date: datetime, duration_min: int = 60) -> list:
    """Генерирует временные слоты для выбранной даты"""
    slots = []
    start = datetime(date.year, date.month, date.day, 8, 0)
    end = datetime(date.year, date.month, date.day, 20, 0)

    current = start
    while current + timedelta(minutes=duration_min) <= end:
        slots.append(current.strftime("%H:%M"))
        current += timedelta(minutes=duration_min)

    return slots