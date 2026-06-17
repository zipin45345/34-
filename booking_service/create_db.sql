-- Создаем новую БД
CREATE DATABASE BookingServiceDB;
GO

-- Переключаемся на нее
USE BookingServiceDB;
GO

-- Таблица пользователей
CREATE TABLE users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    username NVARCHAR(100) NOT NULL UNIQUE,
    password NVARCHAR(255) NOT NULL,
    full_name NVARCHAR(200) NOT NULL,
    phone NVARCHAR(20) NOT NULL,
    is_admin INT DEFAULT 0
);
GO

-- Таблица услуг
CREATE TABLE services (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(150) NOT NULL,
    description NVARCHAR(MAX),
    duration_min INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    is_active INT DEFAULT 1
);
GO

-- Таблица бронирований
CREATE TABLE bookings (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    service_id INT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME NOT NULL,
    status NVARCHAR(50) DEFAULT 'pending',
    created_at DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (service_id) REFERENCES services(id)
);
GO

-- Добавление тестовых услуг
INSERT INTO services (name, description, duration_min, price, is_active) VALUES
('Экспресс-мойка', 'Быстрая мойка кузова', 30, 500.00, 1),
('Полная мойка', 'Мойка кузова + колёс + сушка', 60, 1000.00, 1),
('Химчистка салона', 'Глубокая чистка салона', 120, 3000.00, 1),
('Полировка кузова', 'Восстановление блеска кузова', 90, 2500.00, 1);
GO

-- Добавление тестового админа (пароль: admin123)
INSERT INTO users (username, password, full_name, phone, is_admin) VALUES
('admin', 'admin123', 'Администратор', '8-800-555-35-35', 1);
GO

-- Добавление тестового клиента
INSERT INTO users (username, password, full_name, phone, is_admin) VALUES
('client1', '123456', 'Иванов Иван Иванович', '8-999-123-45-67', 0);
GO

-- Проверка результата
SELECT 'Users:' AS TableName, COUNT(*) AS Count FROM users
UNION
SELECT 'Services:', COUNT(*) FROM services
UNION
SELECT 'Bookings:', COUNT(*) FROM bookings;
GO

