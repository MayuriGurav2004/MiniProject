#!/usr/bin/env python3
"""
Setup script for meal booking system with hotel level classification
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

def setup_meal_booking_system():
    """Create and update tables for meal booking system"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            # Update hotels table to add level classification
            cur.execute("""
                ALTER TABLE hotels 
                ADD COLUMN IF NOT EXISTS level ENUM('low', 'mid', 'high') DEFAULT 'mid',
                ADD COLUMN IF NOT EXISTS lunch_price DECIMAL(10,2) DEFAULT 0.00,
                ADD COLUMN IF NOT EXISTS dinner_price DECIMAL(10,2) DEFAULT 0.00,
                ADD COLUMN IF NOT EXISTS lunch_capacity INT DEFAULT 50,
                ADD COLUMN IF NOT EXISTS dinner_capacity INT DEFAULT 50,
                ADD COLUMN IF NOT EXISTS meal_amenities TEXT
            """)
            
            # Create meal_bookings table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_bookings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    trip_id INT NOT NULL,
                    hotel_id INT NOT NULL,
                    user_id INT NOT NULL,
                    meal_type ENUM('lunch', 'dinner') NOT NULL,
                    booking_date DATE NOT NULL,
                    booking_time TIME NOT NULL,
                    number_of_guests INT DEFAULT 1,
                    price_per_person DECIMAL(10,2) NOT NULL,
                    total_price DECIMAL(10,2) NOT NULL,
                    special_requests TEXT,
                    status ENUM('pending', 'confirmed', 'cancelled', 'completed') DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE,
                    FOREIGN KEY (hotel_id) REFERENCES hotels(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            # Create meal_time_slots table for managing availability
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_time_slots (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    hotel_id INT NOT NULL,
                    meal_type ENUM('lunch', 'dinner') NOT NULL,
                    start_time TIME NOT NULL,
                    end_time TIME NOT NULL,
                    max_capacity INT DEFAULT 50,
                    available_capacity INT DEFAULT 50,
                    is_active BOOLEAN DEFAULT TRUE,
                    FOREIGN KEY (hotel_id) REFERENCES hotels(id) ON DELETE CASCADE
                )
            """)
            
            # Update existing hotels with level classification and meal prices
            cur.execute("SELECT id, price_per_night FROM hotels")
            hotels = cur.fetchall()
            
            for hotel in hotels:
                # Set level based on existing price_per_night
                price_per_night = hotel['price_per_night'] if hotel['price_per_night'] else 0
                
                price_per_night_float = float(price_per_night) if price_per_night else 0
                
                if price_per_night_float >= 15000:
                    level = 'high'
                    lunch_price = price_per_night_float * 0.15  # 15% of room price
                    dinner_price = price_per_night_float * 0.25  # 25% of room price
                elif price_per_night_float >= 8000:
                    level = 'mid'
                    lunch_price = price_per_night_float * 0.12  # 12% of room price
                    dinner_price = price_per_night_float * 0.20  # 20% of room price
                else:
                    level = 'low'
                    lunch_price = price_per_night_float * 0.10  # 10% of room price
                    dinner_price = price_per_night_float * 0.15  # 15% of room price
                
                cur.execute("""
                    UPDATE hotels 
                    SET level = %s, lunch_price = %s, dinner_price = %s
                    WHERE id = %s
                """, [level, lunch_price, dinner_price, hotel['id']])
            
            # Insert default time slots for each hotel
            for hotel in hotels:
                # Lunch time slots (11:00 AM - 3:00 PM)
                lunch_slots = [
                    ('11:00:00', '12:30:00'),
                    ('12:00:00', '13:30:00'),
                    ('13:00:00', '14:30:00'),
                    ('14:00:00', '15:30:00')
                ]
                
                # Dinner time slots (6:00 PM - 11:00 PM)
                dinner_slots = [
                    ('18:00:00', '19:30:00'),
                    ('19:00:00', '20:30:00'),
                    ('20:00:00', '21:30:00'),
                    ('21:00:00', '22:30:00')
                ]
                
                for start_time, end_time in lunch_slots:
                    cur.execute("""
                        INSERT IGNORE INTO meal_time_slots 
                        (hotel_id, meal_type, start_time, end_time, max_capacity, available_capacity)
                        VALUES (%s, 'lunch', %s, %s, 50, 50)
                    """, [hotel['id'], start_time, end_time])
                
                for start_time, end_time in dinner_slots:
                    cur.execute("""
                        INSERT IGNORE INTO meal_time_slots 
                        (hotel_id, meal_type, start_time, end_time, max_capacity, available_capacity)
                        VALUES (%s, 'dinner', %s, %s, 50, 50)
                    """, [hotel['id'], start_time, end_time])
            
            conn.commit()
            print("✅ Meal booking system setup completed successfully!")
            print("📊 Database tables created and updated:")
            print("   - hotels table updated with level and meal pricing")
            print("   - meal_bookings table created")
            print("   - meal_time_slots table created")
            print("   - Default time slots added for all hotels")
            
    except Exception as e:
        print(f"❌ Error setting up meal booking system: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    setup_meal_booking_system()
