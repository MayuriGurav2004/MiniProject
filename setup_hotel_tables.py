#!/usr/bin/env python3
"""
Setup script for hotel booking database tables
"""

import pymysql
import pymysql.cursors
from config import Config

def get_connection():
    return pymysql.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )

def setup_hotel_tables():
    """Create necessary tables for hotel booking system"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            # Create hotels table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS hotels (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    location VARCHAR(255) NOT NULL,
                    rating DECIMAL(3,2) DEFAULT 0.0,
                    description TEXT,
                    amenities TEXT,
                    price_per_night DECIMAL(10,2) DEFAULT 0.00,
                    image_url VARCHAR(500),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Create hotel_bookings table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS hotel_bookings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    trip_id INT NOT NULL,
                    hotel_id INT NOT NULL,
                    check_in_date DATE NOT NULL,
                    check_out_date DATE NOT NULL,
                    number_of_rooms INT DEFAULT 1,
                    number_of_guests INT DEFAULT 1,
                    total_price DECIMAL(10,2) NOT NULL,
                    status ENUM('pending', 'confirmed', 'cancelled', 'completed') DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE,
                    FOREIGN KEY (hotel_id) REFERENCES hotels(id) ON DELETE CASCADE
                )
            """)
            
            # Create booking_logs table for audit trail
            cur.execute("""
                CREATE TABLE IF NOT EXISTS booking_logs (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    booking_id INT NOT NULL,
                    status VARCHAR(50) NOT NULL,
                    changed_by INT,
                    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT,
                    FOREIGN KEY (booking_id) REFERENCES hotel_bookings(id) ON DELETE CASCADE
                )
            """)
            
            # Create booking_modification_requests table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS booking_modification_requests (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    booking_id INT NOT NULL,
                    user_id INT NOT NULL,
                    reason TEXT NOT NULL,
                    status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (booking_id) REFERENCES hotel_bookings(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            # Create booking_cancellation_requests table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS booking_cancellation_requests (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    booking_id INT NOT NULL,
                    user_id INT NOT NULL,
                    reason TEXT NOT NULL,
                    status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (booking_id) REFERENCES hotel_bookings(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            # Insert sample hotels if table is empty
            cur.execute("SELECT COUNT(*) as count FROM hotels")
            hotel_count = cur.fetchone()['count']
            
            if hotel_count == 0:
                sample_hotels = [
                    ('Taj Mahal Palace', 'Mumbai', 4.8, 'Luxury hotel with stunning views', 'WiFi, Pool, Spa, Restaurant', 15000.00, 'https://via.placeholder.com/300x200'),
                    ('The Oberoi', 'New Delhi', 4.7, 'Premium business hotel', 'WiFi, Gym, Business Center, Bar', 12000.00, 'https://via.placeholder.com/300x200'),
                    ('ITC Grand Chola', 'Chennai', 4.6, 'Heritage luxury hotel', 'WiFi, Pool, Spa, Multiple Restaurants', 10000.00, 'https://via.placeholder.com/300x200'),
                    ('The Leela Palace', 'Bangalore', 4.9, 'Ultra-luxury hotel', 'WiFi, Pool, Spa, Fine Dining', 18000.00, 'https://via.placeholder.com/300x200'),
                    ('Hyatt Regency', 'Kolkata', 4.5, 'Modern business hotel', 'WiFi, Gym, Pool, Restaurant', 8000.00, 'https://via.placeholder.com/300x200')
                ]
                
                cur.executemany("""
                    INSERT INTO hotels (name, location, rating, description, amenities, price_per_night, image_url)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, sample_hotels)
                
                print("Sample hotels inserted successfully!")
            
            conn.commit()
            print("Hotel booking tables created successfully!")
            
    except Exception as e:
        print(f"Error creating tables: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    setup_hotel_tables()
