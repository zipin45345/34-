"""Контроллеры для связи интерфейса с бизнес-логикой"""

from tkinter import messagebox
from services import BookingService
from repositories import UserRepository, ServiceRepository, BookingRepository
from db_config import get_session
from exceptions import (
    TimeSlotAlreadyBookedError,
    BookingNotFoundError,
    UserNotFoundError,
    InvalidDateTimeError
)

class AuthController:
    """Контроллер аутентификации"""
    
    def __init__(self):
        self.session = get_session()
        self.user_repo = UserRepository(self.session)
        self.current_user = None
    
    def login(self, username: str, password: str) -> bool:
        user = self.user_repo.get_by_username(username)
        if user and user.password == password:
            self.current_user = user
            return True
        return False
    
    def register(self, username: str, password: str, full_name: str, phone: str) -> bool:
        existing = self.user_repo.get_by_username(username)
        if existing:
            return False
        self.user_repo.create(username, password, full_name, phone)
        return True


class BookingController:
    """Контроллер бронирований"""
    
    def __init__(self, user_id: int):
        self.session = get_session()
        self.user_repo = UserRepository(self.session)
        self.service_repo = ServiceRepository(self.session)
        self.booking_repo = BookingRepository(self.session)
        self.booking_service = BookingService(
            self.user_repo, 
            self.service_repo, 
            self.booking_repo
        )
        self.user_id = user_id
    
    def get_services(self):
        return self.booking_service.get_available_services()
    
    def create_booking(self, service_id: int, start_time_str: str):
        try:
            from datetime import datetime
            start_time = datetime.strptime(start_time_str, "%Y-%m-%d %H:%M")
            result = self.booking_service.create_booking(self.user_id, service_id, start_time)
            messagebox.showinfo("Успех", f"Услуга '{result['service_name']}' забронирована!")
            return result
        except (TimeSlotAlreadyBookedError, InvalidDateTimeError) as e:
            messagebox.showerror("Ошибка", str(e))
            return None
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось забронировать: {str(e)}")
            return None
    
    def get_my_bookings(self):
        return self.booking_service.get_user_bookings(self.user_id)
    
    def cancel_booking(self, booking_id: int):
        try:
            self.booking_service.cancel_booking(booking_id)
            messagebox.showinfo("Успех", "Бронирование отменено")
            return True
        except BookingNotFoundError as e:
            messagebox.showerror("Ошибка", str(e))
            return False
        