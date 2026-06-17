"""Пользовательский интерфейс на Tkinter"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from controllers import AuthController, BookingController

class BookingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Сервис бронирования услуг - Автомойка")
        self.root.geometry("900x600")
        
        self.auth_controller = AuthController()
        self.booking_controller = None
        
        self.show_login_frame()
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_login_frame(self):
        self.clear_window()
        
        frame = tk.Frame(self.root, padx=50, pady=50)
        frame.pack(expand=True)
        
        tk.Label(frame, text="Авторизация", font=("Arial", 20, "bold")).grid(row=0, column=0, columnspan=2, pady=20)
        
        tk.Label(frame, text="Логин:").grid(row=1, column=0, sticky="e", pady=5)
        self.login_entry = tk.Entry(frame, width=30)
        self.login_entry.grid(row=1, column=1, pady=5)
        
        tk.Label(frame, text="Пароль:").grid(row=2, column=0, sticky="e", pady=5)
        self.password_entry = tk.Entry(frame, show="*", width=30)
        self.password_entry.grid(row=2, column=1, pady=5)
        
        tk.Button(frame, text="Войти", command=self.login, width=15).grid(row=3, column=0, pady=10, padx=5)
        tk.Button(frame, text="Регистрация", command=self.show_register_frame, width=15).grid(row=3, column=1, pady=10, padx=5)
    
    def login(self):
        username = self.login_entry.get()
        password = self.password_entry.get()
        
        if self.auth_controller.login(username, password):
            self.booking_controller = BookingController(self.auth_controller.current_user.id)
            self.show_main_frame()
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль")
    
    def show_register_frame(self):
        self.clear_window()
        
        frame = tk.Frame(self.root, padx=50, pady=50)
        frame.pack(expand=True)
        
        tk.Label(frame, text="Регистрация", font=("Arial", 20, "bold")).grid(row=0, column=0, columnspan=2, pady=20)
        
        fields = ["Логин:", "Пароль:", "ФИО:", "Телефон:"]
        self.reg_entries = {}
        
        for i, field in enumerate(fields):
            tk.Label(frame, text=field).grid(row=i+1, column=0, sticky="e", pady=5)
            entry = tk.Entry(frame, width=30)
            entry.grid(row=i+1, column=1, pady=5)
            self.reg_entries[field.strip(":")] = entry
        
        tk.Button(frame, text="Зарегистрироваться", command=self.register, width=20).grid(row=5, column=0, columnspan=2, pady=20)
        tk.Button(frame, text="Назад", command=self.show_login_frame, width=10).grid(row=6, column=0, columnspan=2)
    
    def register(self):
        data = {k: v.get() for k, v in self.reg_entries.items()}
        
        if self.auth_controller.register(data["Логин"], data["Пароль"], data["ФИО"], data["Телефон"]):
            messagebox.showinfo("Успех", "Регистрация успешна! Теперь войдите.")
            self.show_login_frame()
        else:
            messagebox.showerror("Ошибка", "Пользователь с таким логином уже существует")
    
    def show_main_frame(self):
        self.clear_window()
        
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Вкладка "Услуги"
        services_frame = ttk.Frame(notebook)
        notebook.add(services_frame, text="Услуги")
        self.show_services_frame(services_frame)
        
        # Вкладка "Мои бронирования"
        bookings_frame = ttk.Frame(notebook)
        notebook.add(bookings_frame, text="Мои бронирования")
        self.show_bookings_frame(bookings_frame)
        
        # Выход
        tk.Button(self.root, text="Выйти", command=self.show_login_frame, bg="red", fg="white").pack(pady=5)
    
    def show_services_frame(self, parent):
        services = self.booking_controller.get_services()
        
        # Таблица услуг
        columns = ("ID", "Название", "Описание", "Длительность (мин)", "Цена (руб)")
        tree = ttk.Treeview(parent, columns=columns, show="headings", height=10)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        for service in services:
            tree.insert("", "end", values=(
                service["id"],
                service["name"],
                service["description"][:30],
                service["duration_min"],
                service["price"]
            ))
        
        tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Форма бронирования
        form_frame = tk.LabelFrame(parent, text="Бронирование", padx=10, pady=10)
        form_frame.pack(pady=10, padx=10, fill="x")
        
        tk.Label(form_frame, text="ID услуги:").grid(row=0, column=0, padx=5, pady=5)
        self.service_id_entry = tk.Entry(form_frame, width=10)
        self.service_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Дата и время (ГГГГ-ММ-ДД ЧЧ:ММ):").grid(row=1, column=0, padx=5, pady=5)
        self.datetime_entry = tk.Entry(form_frame, width=25)
        self.datetime_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Забронировать", command=self.book_service, bg="green", fg="white").grid(row=2, column=0, columnspan=2, pady=10)
    
    def book_service(self):
        try:
            service_id = int(self.service_id_entry.get())
            start_time = self.datetime_entry.get()
            self.booking_controller.create_booking(service_id, start_time)
            self.refresh_bookings()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные данные")
    
    def show_bookings_frame(self, parent):
        # Таблица бронирований
        columns = ("ID", "Услуга", "Начало", "Конец", "Цена", "Статус")
        self.bookings_tree = ttk.Treeview(parent, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.bookings_tree.heading(col, text=col)
            self.bookings_tree.column(col, width=120)
        
        self.bookings_tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        tk.Button(parent, text="Отменить выбранное", command=self.cancel_booking, bg="orange").pack(pady=5)
        
        self.refresh_bookings()
    
    def refresh_bookings(self):
        if hasattr(self, 'bookings_tree'):
            for item in self.bookings_tree.get_children():
                self.bookings_tree.delete(item)
            
            bookings = self.booking_controller.get_my_bookings()
            for booking in bookings:
                self.bookings_tree.insert("", "end", values=(
                    booking["id"],
                    booking["service_name"],
                    booking["start_time"],
                    booking["end_time"],
                    booking["price"],
                    booking["status"]
                ))
    
    def cancel_booking(self):
        selected = self.bookings_tree.selection()
        if selected:
            booking_id = self.bookings_tree.item(selected[0])["values"][0]
            if self.booking_controller.cancel_booking(booking_id):
                self.refresh_bookings()
                