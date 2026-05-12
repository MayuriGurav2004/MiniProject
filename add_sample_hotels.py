#!/usr/bin/env python3
"""
Add sample hotels to the database for testing
"""

import pymysql
from config import Config

def add_sample_hotels():
    """Add sample hotels to the database"""
    try:
        # Connect to database
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB,
            cursorclass=pymysql.cursors.DictCursor
        )
        
        sample_hotels = [
            {
                'name': 'Taj Mahal Hotel',
                'location': 'Mumbai',
                'price_per_night': 8500.00,
                'rating': 4.5,
                'description': 'Luxury hotel with stunning city views and world-class amenities',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Parking, Bar, Room Service'
            },
            {
                'name': 'Marriott Resort',
                'location': 'Goa',
                'price_per_night': 6500.00,
                'rating': 4.3,
                'description': 'Beachfront resort with private beach access and water sports',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Beach Access, Water Sports, Kids Club'
            },
            {
                'name': 'Hilton Garden Inn',
                'location': 'Bangalore',
                'price_per_night': 4500.00,
                'rating': 4.2,
                'description': 'Modern business hotel with excellent conference facilities',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Business Center, Conference Rooms, Parking'
            },
            {
                'name': 'Leela Palace',
                'location': 'Delhi',
                'price_per_night': 12000.00,
                'rating': 4.8,
                'description': 'Ultra-luxury palace hotel with heritage architecture',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Butler Service, Palace Tours, Fine Dining'
            },
            {
                'name': 'Hyatt Regency',
                'location': 'Chennai',
                'price_per_night': 5500.00,
                'rating': 4.1,
                'description': 'Premium business hotel with excellent connectivity',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Business Center, Airport Shuttle, Parking'
            },
            {
                'name': 'ITC Grand Chola',
                'location': 'Chennai',
                'price_per_night': 7500.00,
                'rating': 4.6,
                'description': 'Luxury hotel inspired by South Indian architecture',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Fine Dining, Shopping Arcade, Parking'
            },
            {
                'name': 'Oberoi Udaivilas',
                'location': 'Udaipur',
                'price_per_night': 15000.00,
                'rating': 4.9,
                'description': 'Palatial hotel overlooking Lake Pichola',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Lake Access, Boat Rides, Palace Tours'
            },
            {
                'name': 'Rambagh Palace',
                'location': 'Jaipur',
                'price_per_night': 13000.00,
                'rating': 4.7,
                'description': 'Former royal palace converted into luxury hotel',
                'amenities': 'WiFi, Pool, Restaurant, Gym, Spa, Palace Tours, Heritage Walks, Fine Dining'
            }
        ]
        
        with conn.cursor() as cur:
            for hotel in sample_hotels:
                cur.execute("""
                    INSERT INTO hotels (name, location, price_per_night, rating, description, amenities)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    hotel['name'],
                    hotel['location'],
                    hotel['price_per_night'],
                    hotel['rating'],
                    hotel['description'],
                    hotel['amenities']
                ))
        
        conn.commit()
        print(f"✅ Successfully added {len(sample_hotels)} sample hotels to the database!")
        
        # Display added hotels
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, location, price_per_night FROM hotels ORDER BY id")
            hotels = cur.fetchall()
            print("\n📋 Added Hotels:")
            for hotel in hotels:
                print(f"  ID: {hotel['id']} - {hotel['name']} ({hotel['location']}) - ₹{hotel['price_per_night']}/night")
        
    except Exception as e:
        print(f"❌ Error adding sample hotels: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    add_sample_hotels()
