"""Кастомные исключения для сервиса бронирования"""

class BookingError(Exception):
    """Базовое исключение для бронирования"""
    pass

class TimeSlotAlreadyBookedError(BookingError):
    """Временной слот уже занят"""
    pass

class BookingNotFoundError(BookingError):
    """Бронирование не найдено"""
    pass

class BookingAlreadyCancelledError(BookingError):
    """Бронирование уже отменено"""
    pass

class ServiceNotFoundError(BookingError):
    """Услуга не найдена"""
    pass

class UserNotFoundError(BookingError):
    """Пользователь не найден"""
    pass

class InvalidDateTimeError(BookingError):
    """Некорректная дата/время"""
    pass
