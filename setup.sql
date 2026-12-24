CREATE DATABASE IF NOT EXISTS rental_motor CHARACTER SET utf8mb4;
CREATE USER IF NOT EXISTS 'rental'@'localhost' IDENTIFIED BY 'rental123';
GRANT ALL PRIVILEGES ON rental_motor.* TO 'rental'@'localhost';
