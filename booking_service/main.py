"""Точка входа в приложение"""

import tkinter as tk
from ui import BookingApp
from db_config import init_db

def main():
    # Инициализация базы данных
    try:
        init_db()
        print("База данных успешно инициализирована")
    except Exception as e:
        print(f"Ошибка инициализации БД: {e}")
    
    # Запуск GUI
    root = tk.Tk()
    app = BookingApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()