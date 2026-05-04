CREATE DATABASE music_shop;

USE music_shop;

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
);

INSERT INTO products (name, category, price) VALUES
('Fender Stratocaster', 'Guitar', 1200),
('Yamaha Acoustic Guitar', 'Guitar', 300),
('Roland Keyboard', 'Keyboard', 900),
('Pearl Drum Set', 'Drums', 1500);