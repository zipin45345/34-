"""Бизнес-логика сервиса бронирования"""

from datetime import datetime, timedelta
from typing import List
from repositories import UserRepository, ServiceRepository, BookingRepository
from exceptions import (
    TimeSlotAlreadyBookedError,
    BookingNotFoundError,
    ServiceNotFoundError,
    UserNotFoundError,
    InvalidDateTimeError
)

class BookingService:
    def __init__(self, user_repo: UserRepository, service_repo: ServiceRepository, booking_repo: BookingRepository):
        self.user_repo = user_repo
        self.service_repo = service_repo
        self.booking_repo = booking_repo
    
    def _is_time_slot_taken(self, service_id: int, start_time: datetime) -> bool:
        """Проверяет, занят ли временной слот"""
        bookings = self.booking_repo.get_bookings_by_time(service_id, start_time)
        return len(bookings) > 0
    
    def _validate_booking_time(self, start_time: datetime, service_duration: int) -> None:
        """Проверяет корректность времени бронирования"""
        if start_time < datetime.now():
            raise InvalidDateTimeError("Нельзя забронировать время в прошлом")
        
        # Проверка на рабочие часы (8:00 - 20:00)
        if start_time.hour < 8 or start_time.hour >= 20:
            raise InvalidDateTimeError("Бронирование возможно с 8:00 до 20:00")
    
    def create_booking(self, user_id: int, service_id: int, start_time: datetime) -> dict:
        """Создает новое бронирование"""
        # Проверяем существование пользователя
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundError("Пользователь не найден")
        
        # Проверяем существование услуги
        service = self.service_repo.get_by_id(service_id)
        if not service:
            raise ServiceNotFoundError("Услуга не найдена")
        
        # Проверяем время
        self._validate_booking_time(start_time, service.duration_min)
        
        # Проверяем, свободно ли время
        if self._is_time_slot_taken(service_id, start_time):
            raise TimeSlotAlreadyBookedError("Это время уже занято")
        
        # Вычисляем время окончания
        end_time = start_time + timedelta(minutes=service.duration_min)
        
        # Создаем бронирование
        booking = self.booking_repo.create(user_id, service_id, start_time, end_time)
        
        return {
            "id": booking.id,
            "user_id": booking.user_id,
            "service_name": service.name,
            "start_time": booking.start_time.strftime("%Y-%m-%d %H:%M"),
            "end_time": booking.end_time.strftime("%Y-%m-%d %H:%M"),
            "price": float(service.price),
            "status": booking.status
        }
    
    def cancel_booking(self, booking_id: int) -> None:
        """Отменяет бронирование"""
        booking = self.booking_repo.get_by_id(booking_id)
        if not booking:
            raise BookingNotFoundError("Бронирование не найдено")
        
        if booking.status == "cancelled":
            raise Exception("Бронирование уже отменено")
        
        self.booking_repo.update_status(booking_id, "cancelled")
    
    def get_user_bookings(self, user_id: int) -> List[dict]:
        """Получает все бронирования пользователя"""
        bookings = self.booking_repo.get_user_bookings(user_id)
        
        result = []
        for booking in bookings:
            result.append({
                "id": booking.id,
                "service_name": booking.service.name,
                "start_time": booking.start_time.strftime("%Y-%m-%d %H:%M"),
                "end_time": booking.end_time.strftime("%Y-%m-%d %H:%M"),
                "price": float(booking.service.price),
                "status": booking.status
            })
        return result
    
    def get_available_services(self) -> List[dict]:
        """Получает список доступных услуг"""
        services = self.service_repo.get_all_active()
        return [
            {
                "id": s.id,
                "name": s.name,
                "description": s.description,
                "duration_min": s.duration_min,
                "price": float(s.price)
            }
            for s in services
        ]
    
    def confirm_booking(self, booking_id: int) -> None:
        """Подтверждает бронирование (только для админа)"""
        booking = self.booking_repo.get_by_id(booking_id)
        if not booking:
            raise BookingNotFoundError("Бронирование не найдено")
        self.booking_repo.update_status(booking_id, "confirmed")