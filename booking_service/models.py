"""Модели базы данных для сервиса бронирования"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, DECIMAL, Text
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
Base = declarative_base()
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    full_name = Column(String(200), nullable=False)
    phone = Column(String(20), nullable=False)
    is_admin = Column(Integer, default=0)  # 0=пользователь, 1=админ

    bookings = relationship("Booking", back_populates="user")


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    description = Column(Text)
    duration_min = Column(Integer, nullable=False)  # длительность в минутах
    price = Column(DECIMAL(10, 2), nullable=False)
    is_active = Column(Integer, default=1)

    bookings = relationship("Booking", back_populates="service")
class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    status = Column(String(50), default="pending")  # pending, confirmed, completed, cancelled
    created_at = Column(DateTime, default=datetime.now)

    user = relationship("User", back_populates="bookings")
    service = relationship("Service", back_populates="bookings")
    