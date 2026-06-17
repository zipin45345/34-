"""Репозитории для работы с базой данных"""

from sqlalchemy.orm import Session
from models import User, Service, Booking
from datetime import datetime
from typing import List, Optional


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, username: str, password: str, full_name: str, phone: str) -> User:
        user = User(
            username=username,
            password=password,  # ВНИМАНИЕ: пароли нужно хешировать!
            full_name=full_name,
            phone=phone
        )
        self.session.add(user)
        self.session.commit()  # 👈 ЭТА СТРОКА ОБЯЗАТЕЛЬНА!
        self.session.refresh(user)  # 👈 Обновить объект
        return user

    def get_by_username(self, username: str) -> Optional[User]:
        return self.session.query(User).filter_by(username=username).first()

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.session.query(User).get(user_id)


class ServiceRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all_active(self) -> List[Service]:
        return self.session.query(Service).filter_by(is_active=1).all()

    def get_by_id(self, service_id: int) -> Optional[Service]:
        return self.session.query(Service).get(service_id)

    def create(self, name: str, description: str, duration_min: int, price: float) -> Service:
        service = Service(
            name=name,
            description=description,
            duration_min=duration_min,
            price=price
        )
        self.session.add(service)
        self.session.commit()
        return service


class BookingRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, user_id: int, service_id: int, start_time: datetime, end_time: datetime) -> Booking:
        booking = Booking(
            user_id=user_id,
            service_id=service_id,
            start_time=start_time,
            end_time=end_time,
            status="pending"
        )
        self.session.add(booking)
        self.session.commit()
        return booking

    def get_by_id(self, booking_id: int) -> Optional[Booking]:
        return self.session.query(Booking).get(booking_id)

    def get_user_bookings(self, user_id: int) -> List[Booking]:
        return self.session.query(Booking).filter_by(user_id=user_id).order_by(Booking.start_time).all()

    def get_all_bookings(self) -> List[Booking]:
        return self.session.query(Booking).order_by(Booking.start_time).all()

    def get_bookings_by_time(self, service_id: int, start_time: datetime) -> List[Booking]:
        return self.session.query(Booking).filter(
            Booking.service_id == service_id,
            Booking.start_time == start_time,
            Booking.status.in_(["pending", "confirmed"])
        ).all()

    def update_status(self, booking_id: int, status: str) -> Optional[Booking]:
        booking = self.get_by_id(booking_id)
        if booking:
            booking.status = status
            self.session.commit()
        return booking

    def delete(self, booking_id: int) -> bool:
        booking = self.get_by_id(booking_id)
        if booking:
            self.session.delete(booking)
            self.session.commit()
            return True
        return False