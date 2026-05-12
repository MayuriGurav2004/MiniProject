#!/usr/bin/env python3
"""
Add sample meal hotel data to demonstrate budget-aware booking functionality
"""

import pymysql
import pymysql.cursors
from config import Config
import random

def get_connection():
    return pymysql.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )

def add_sample_meal_hotels():
    """Add sample meal hotels with different levels and pricing"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            # Sample hotels with different levels and realistic pricing
            sample_hotels = [
                # Low Budget Hotels (₹3,000-7,000 per night)
                {
                    'place_name': 'Mumbai',
                    'hotel_name': 'Saffron Garden',
                    'price_per_night': 3500,
                    'rating': 3.2,
                    'facilities': 'Free WiFi, Parking, Restaurant',
                    'address': 'Andheri East, Mumbai',
                    'level': 'low'
                },
                {
                    'place_name': 'Mumbai',
                    'hotel_name': 'Spice Route Inn',
                    'price_per_night': 4500,
                    'rating': 3.5,
                    'facilities': 'AC, Restaurant, Room Service',
                    'address': 'Bandra West, Mumbai',
                    'level': 'low'
                },
                {
                    'place_name': 'Delhi',
                    'hotel_name': 'Golden Spice',
                    'price_per_night': 4000,
                    'rating': 3.3,
                    'facilities': 'Free WiFi, Parking, 24/7 Reception',
                    'address': 'Karol Bagh, Delhi',
                    'level': 'low'
                },
                
                # Mid Range Hotels (₹8,000-15,000 per night)
                {
                    'place_name': 'Mumbai',
                    'hotel_name': 'Taj Mahal Palace',
                    'price_per_night': 12000,
                    'rating': 4.5,
                    'facilities': 'Luxury Spa, Fine Dining, Pool, Gym',
                    'address': 'Colaba, Mumbai',
                    'level': 'mid'
                },
                {
                    'place_name': 'Mumbai',
                    'hotel_name': 'Marriott Suites',
                    'price_per_night': 10000,
                    'rating': 4.3,
                    'facilities': 'Business Center, Pool, Restaurant, Bar',
                    'address': 'Juhu, Mumbai',
                    'level': 'mid'
                },
                {
                    'place_name': 'Delhi',
                    'hotel_name': 'Imperial Delhi',
                    'price_per_night': 11000,
                    'rating': 4.4,
                    'facilities': 'Heritage Property, Spa, Multiple Restaurants',
                    'address': 'Janpath, Delhi',
                    'level': 'mid'
                },
                {
                    'place_name': 'Bangalore',
                    'hotel_name': 'Leela Palace',
                    'price_per_night': 13000,
                    'rating': 4.6,
                    'facilities': 'Luxury Spa, Pool, Business Center, Fine Dining',
                    'address': 'MG Road, Bangalore',
                    'level': 'mid'
                },
                
                # High End Hotels (₹20,000+ per night)
                {
                    'place_name': 'Mumbai',
                    'hotel_name': 'Taj Lands End',
                    'price_per_night': 25000,
                    'rating': 4.8,
                    'facilities': 'Luxury Suites, Private Beach, Spa, Helipad',
                    'address': 'Bandra Stand, Mumbai',
                    'level': 'high'
                },
                {
                    'place_name': 'Delhi',
                    'hotel_name': 'The Oberoi',
                    'price_per_night': 22000,
                    'rating': 4.9,
                    'facilities': 'Presidential Suites, Private Butler, Spa, Golf',
                    'address': 'Dr. Zakir Hussain Marg, Delhi',
                    'level': 'high'
                },
                {
                    'place_name': 'Bangalore',
                    'hotel_name': 'Ritz-Carlton',
                    'price_per_night': 28000,
                    'rating': 4.9,
                    'facilities': 'Penthouse Suites, Private Elevator, Spa, Club Lounge',
                    'address': 'Residency Road, Bangalore',
                    'level': 'high'
                }
            ]
            
            # Clear existing hotels to avoid duplicates
            cur.execute("DELETE FROM hotels")
            
            # Insert sample hotels
            for hotel in sample_hotels:
                # Calculate meal prices based on hotel level and room price
                if hotel['level'] == 'low':
                    lunch_price = hotel['price_per_night'] * 0.10  # 10% of room price
                    dinner_price = hotel['price_per_night'] * 0.15  # 15% of room price
                elif hotel['level'] == 'mid':
                    lunch_price = hotel['price_per_night'] * 0.12  # 12% of room price
                    dinner_price = hotel['price_per_night'] * 0.20  # 20% of room price
                else:  # high
                    lunch_price = hotel['price_per_night'] * 0.15  # 15% of room price
                    dinner_price = hotel['price_per_night'] * 0.25  # 25% of room price
                
                cur.execute("""
                    INSERT INTO hotels 
                    (place_name, hotel_name, price_per_night, rating, facilities, address, 
                     level, lunch_price, dinner_price, lunch_capacity, dinner_capacity, meal_amenities, is_active)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1)
                """, [
                    hotel['place_name'],
                    hotel['hotel_name'],
                    hotel['price_per_night'],
                    hotel['rating'],
                    hotel['facilities'],
                    hotel['address'],
                    hotel['level'],
                    lunch_price,
                    dinner_price,
                    50,  # lunch_capacity
                    50,  # dinner_capacity
                    f'Buffet, {hotel["facilities"]}'  # meal_amenities
                ])
            
            # Get all hotel IDs
            cur.execute("SELECT id, level FROM hotels")
            hotels = cur.fetchall()
            
            # Clear existing time slots
            cur.execute("DELETE FROM meal_time_slots")
            
            # Add time slots for each hotel
            for hotel in hotels:
                hotel_id = hotel['id']
                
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
                        INSERT INTO meal_time_slots 
                        (hotel_id, meal_type, start_time, end_time, max_capacity, available_capacity, is_active)
                        VALUES (%s, 'lunch', %s, %s, 50, 50, 1)
                    """, [hotel_id, start_time, end_time])
                
                for start_time, end_time in dinner_slots:
                    cur.execute("""
                        INSERT INTO meal_time_slots 
                        (hotel_id, meal_type, start_time, end_time, max_capacity, available_capacity, is_active)
                        VALUES (%s, 'dinner', %s, %s, 50, 50, 1)
                    """, [hotel_id, start_time, end_time])
            
            conn.commit()
            
            # Display summary
            cur.execute("SELECT COUNT(*) as total FROM hotels")
            total_hotels = cur.fetchone()['total']
            
            cur.execute("SELECT level, COUNT(*) as count FROM hotels GROUP BY level")
            level_counts = cur.fetchall()
            
            print("✅ Sample meal hotels added successfully!")
            print(f"📊 Summary:")
            print(f"   - Total hotels: {total_hotels}")
            for level_count in level_counts:
                print(f"   - {level_count['level'].title()} level: {level_count['count']} hotels")
            
            # Show some sample prices
            cur.execute("SELECT hotel_name, level, lunch_price, dinner_price FROM hotels ORDER BY lunch_price")
            hotels_with_prices = cur.fetchall()
            
            print(f"\n💰 Sample Meal Prices:")
            for hotel in hotels_with_prices[:6]:  # Show first 6
                print(f"   - {hotel['hotel_name']} ({hotel['level']}): Lunch ₹{hotel['lunch_price']:.0f}, Dinner ₹{hotel['dinner_price']:.0f}")
            
    except Exception as e:
        print(f"❌ Error adding sample hotels: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    add_sample_meal_hotels()
