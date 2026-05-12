#!/usr/bin/env python3
"""
Populate meal_restaurants table with sample data similar to hotel booking system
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

def populate_meal_restaurants():
    """Populate meal_restaurants table with sample data"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            print("🍽️ Populating meal restaurants with sample data...")
            
            # Sample restaurants with different cuisines and price ranges
            sample_restaurants = [
                # Budget Restaurants
                {
                    'restaurant_name': 'Saffron Garden',
                    'cuisine_type': 'indian',
                    'location': 'Andheri East, Mumbai',
                    'city': 'Mumbai',
                    'rating': 3.8,
                    'price_range': 'budget',
                    'average_meal_price': 500,
                    'lunch_price': 350,
                    'dinner_price': 450,
                    'speciality_dishes': 'Butter Chicken, Dal Makhani, Naan',
                    'facilities': 'Free WiFi, Parking, Home Delivery',
                    'seating_capacity': 80,
                    'lunch_capacity': 40,
                    'dinner_capacity': 40,
                    'contact_phone': '022-28345678',
                    'contact_email': 'info@saffrongarden.com',
                    'opening_hours': '11:00 AM - 11:00 PM',
                    'parking_available': True,
                    'outdoor_seating': False,
                    'delivery_available': True,
                    'takeout_available': True,
                    'reservation_required': False
                },
                {
                    'restaurant_name': 'Spice Route Inn',
                    'cuisine_type': 'chinese',
                    'location': 'Bandra West, Mumbai',
                    'city': 'Mumbai',
                    'rating': 4.0,
                    'price_range': 'budget',
                    'average_meal_price': 600,
                    'lunch_price': 450,
                    'dinner_price': 550,
                    'speciality_dishes': 'Noodles, Spring Rolls, Manchurian',
                    'facilities': 'Free WiFi, Parking, Takeaway',
                    'seating_capacity': 60,
                    'lunch_capacity': 30,
                    'dinner_capacity': 30,
                    'contact_phone': '022-26456789',
                    'contact_email': 'hello@spiceroute.in',
                    'opening_hours': '12:00 PM - 10:30 PM',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': True,
                    'takeout_available': True,
                    'reservation_required': False
                },
                {
                    'restaurant_name': 'Golden Dragon',
                    'cuisine_type': 'thai',
                    'location': 'Karol Bagh, Delhi',
                    'city': 'Delhi',
                    'rating': 3.9,
                    'price_range': 'budget',
                    'average_meal_price': 550,
                    'lunch_price': 400,
                    'dinner_price': 500,
                    'speciality_dishes': 'Pad Thai, Tom Yum Soup, Green Curry',
                    'facilities': 'Free WiFi, Parking, Home Delivery',
                    'seating_capacity': 70,
                    'lunch_capacity': 35,
                    'dinner_capacity': 35,
                    'contact_phone': '011-23456789',
                    'contact_email': 'info@goldendragon.in',
                    'opening_hours': '11:30 AM - 10:00 PM',
                    'parking_available': True,
                    'outdoor_seating': False,
                    'delivery_available': True,
                    'takeout_available': True,
                    'reservation_required': False
                },
                
                # Moderate Restaurants
                {
                    'restaurant_name': 'Taj Mahal Palace Restaurant',
                    'cuisine_type': 'indian',
                    'location': 'Colaba, Mumbai',
                    'city': 'Mumbai',
                    'rating': 4.5,
                    'price_range': 'moderate',
                    'average_meal_price': 1200,
                    'lunch_price': 1000,
                    'dinner_price': 1500,
                    'speciality_dishes': 'Royal Thali, Kebabs, Biryani',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Live Music',
                    'seating_capacity': 150,
                    'lunch_capacity': 75,
                    'dinner_capacity': 75,
                    'contact_phone': '022-66653333',
                    'contact_email': 'dining@tajmahalpalace.com',
                    'website': 'www.tajmahalpalace.com',
                    'opening_hours': '12:00 PM - 2:30 AM',
                    'dress_code': 'Smart Casual',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': False,
                    'takeout_available': True,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'Marriott Dining Room',
                    'cuisine_type': 'continental',
                    'location': 'Juhu, Mumbai',
                    'city': 'Mumbai',
                    'rating': 4.3,
                    'price_range': 'moderate',
                    'average_meal_price': 1000,
                    'lunch_price': 800,
                    'dinner_price': 1200,
                    'speciality_dishes': 'Grilled Salmon, Pasta, Risotto',
                    'facilities': 'Free WiFi, Parking, Bar, Private Dining',
                    'seating_capacity': 120,
                    'lunch_capacity': 60,
                    'dinner_capacity': 60,
                    'contact_phone': '022-66654444',
                    'contact_email': 'dining@marriott.com',
                    'opening_hours': '6:30 AM - 11:00 PM',
                    'parking_available': True,
                    'outdoor_seating': False,
                    'delivery_available': True,
                    'takeout_available': True,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'Imperial Spice',
                    'cuisine_type': 'fusion',
                    'location': 'Janpath, Delhi',
                    'city': 'Delhi',
                    'rating': 4.4,
                    'price_range': 'moderate',
                    'average_meal_price': 1100,
                    'lunch_price': 900,
                    'dinner_price': 1300,
                    'speciality_dishes': 'Fusion Curries, Continental Indian',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Live Music',
                    'seating_capacity': 100,
                    'lunch_capacity': 50,
                    'dinner_capacity': 50,
                    'contact_phone': '011-43663333',
                    'contact_email': 'info@imperialspice.com',
                    'opening_hours': '11:00 AM - 11:30 PM',
                    'dress_code': 'Smart Casual',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': False,
                    'takeout_available': True,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'Leela Gourmet',
                    'cuisine_type': 'italian',
                    'location': 'MG Road, Bangalore',
                    'city': 'Bangalore',
                    'rating': 4.6,
                    'price_range': 'moderate',
                    'average_meal_price': 1300,
                    'lunch_price': 1000,
                    'dinner_price': 1600,
                    'speciality_dishes': 'Wood-fired Pizza, Pasta, Risotto',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Private Dining',
                    'seating_capacity': 140,
                    'lunch_capacity': 70,
                    'dinner_capacity': 70,
                    'contact_phone': '080-55667788',
                    'contact_email': 'dining@leela.com',
                    'opening_hours': '12:00 PM - 11:00 PM',
                    'dress_code': 'Smart Casual',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': False,
                    'takeout_available': True,
                    'reservation_required': True
                },
                
                # Luxury Restaurants
                {
                    'restaurant_name': 'Taj Lands End Dining',
                    'cuisine_type': 'continental',
                    'location': 'Bandra Stand, Mumbai',
                    'city': 'Mumbai',
                    'rating': 4.8,
                    'price_range': 'luxury',
                    'average_meal_price': 2500,
                    'lunch_price': 2000,
                    'dinner_price': 3000,
                    'speciality_dishes': 'Lobster Thermidor, Foie Gras, Caviar',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Private Butler, Helipad Access',
                    'seating_capacity': 80,
                    'lunch_capacity': 40,
                    'dinner_capacity': 40,
                    'contact_phone': '022-66658888',
                    'contact_email': 'presidential@tajlandsend.com',
                    'website': 'www.tajlandsend.com',
                    'opening_hours': '7:00 PM - 12:00 AM',
                    'dress_code': 'Formal',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': False,
                    'takeout_available': False,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'The Oberoi Grill',
                    'cuisine_type': 'continental',
                    'location': 'Dr. Zakir Hussain Marg, Delhi',
                    'city': 'Delhi',
                    'rating': 4.9,
                    'price_range': 'luxury',
                    'average_meal_price': 3000,
                    'lunch_price': 2200,
                    'dinner_price': 3500,
                    'speciality_dishes': 'Wagyu Beef, Truffle Pasta, Oysters',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Private Butler, Golf Access',
                    'seating_capacity': 60,
                    'lunch_capacity': 30,
                    'dinner_capacity': 30,
                    'contact_phone': '011-43669999',
                    'contact_email': 'grill@oberoi.com',
                    'opening_hours': '12:30 PM - 2:30 AM',
                    'dress_code': 'Formal',
                    'parking_available': True,
                    'outdoor_seating': False,
                    'delivery_available': False,
                    'takeout_available': False,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'Ritz-Carlton Fine Dining',
                    'cuisine_type': 'french',
                    'location': 'Residency Road, Bangalore',
                    'city': 'Bangalore',
                    'rating': 4.9,
                    'price_range': 'luxury',
                    'average_meal_price': 3500,
                    'lunch_price': 2500,
                    'dinner_price': 4000,
                    'speciality_dishes': 'Escargot, Duck Confit, Soufflé',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Private Butler, Club Lounge',
                    'seating_capacity': 50,
                    'lunch_capacity': 25,
                    'dinner_capacity': 25,
                    'contact_phone': '080-55669999',
                    'contact_email': 'dining@ritzcarlton.com',
                    'opening_hours': '7:00 PM - 12:00 AM',
                    'dress_code': 'Formal',
                    'parking_available': True,
                    'outdoor_seating': False,
                    'delivery_available': False,
                    'takeout_available': False,
                    'reservation_required': True
                },
                {
                    'restaurant_name': 'Japanese Garden',
                    'cuisine_type': 'japanese',
                    'location': 'Worli, Mumbai',
                    'city': 'Mumbai',
                    'rating': 4.7,
                    'price_range': 'luxury',
                    'average_meal_price': 2800,
                    'lunch_price': 2000,
                    'dinner_price': 3200,
                    'speciality_dishes': 'Sushi, Sashimi, Teppanyaki, Ramen',
                    'facilities': 'Free WiFi, Valet Parking, Bar, Private Dining',
                    'seating_capacity': 70,
                    'lunch_capacity': 35,
                    'dinner_capacity': 35,
                    'contact_phone': '022-66657777',
                    'contact_email': 'info@japanesegarden.com',
                    'opening_hours': '12:00 PM - 11:30 PM',
                    'dress_code': 'Smart Casual',
                    'parking_available': True,
                    'outdoor_seating': True,
                    'delivery_available': False,
                    'takeout_available': True,
                    'reservation_required': True
                }
            ]
            
            # Insert sample restaurants
            for restaurant in sample_restaurants:
                cur.execute("""
                    INSERT INTO meal_restaurants (
                        restaurant_name, cuisine_type, location, city, rating, price_range,
                        average_meal_price, lunch_price, dinner_price, speciality_dishes,
                        facilities, seating_capacity, lunch_capacity, dinner_capacity,
                        contact_phone, contact_email, website, opening_hours, dress_code,
                        parking_available, outdoor_seating, delivery_available,
                        takeout_available, reservation_required, is_active
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1)
                """, (
                    restaurant['restaurant_name'],
                    restaurant['cuisine_type'],
                    restaurant['location'],
                    restaurant['city'],
                    restaurant['rating'],
                    restaurant['price_range'],
                    restaurant['average_meal_price'],
                    restaurant['lunch_price'],
                    restaurant['dinner_price'],
                    restaurant['speciality_dishes'],
                    restaurant['facilities'],
                    restaurant['seating_capacity'],
                    restaurant['lunch_capacity'],
                    restaurant['dinner_capacity'],
                    restaurant['contact_phone'],
                    restaurant['contact_email'],
                    restaurant.get('website', ''),
                    restaurant['opening_hours'],
                    restaurant.get('dress_code', ''),
                    restaurant['parking_available'],
                    restaurant['outdoor_seating'],
                    restaurant['delivery_available'],
                    restaurant['takeout_available'],
                    restaurant['reservation_required']
                ))
            
            # Get restaurant IDs for adding amenities
            cur.execute("SELECT id, restaurant_name FROM meal_restaurants")
            restaurants = cur.fetchall()
            
            # Get amenity IDs
            cur.execute("SELECT id, amenity_name FROM meal_amenities")
            amenities = cur.fetchall()
            
            # Add amenities to restaurants
            amenity_mapping = {
                'Saffron Garden': ['Free WiFi', 'Air Conditioning', 'Parking', 'Kids Menu', 'Home Delivery', 'Takeaway'],
                'Spice Route Inn': ['Free WiFi', 'Air Conditioning', 'Parking', 'Outdoor Seating', 'Home Delivery', 'Takeaway'],
                'Golden Dragon': ['Free WiFi', 'Air Conditioning', 'Parking', 'Home Delivery', 'Takeaway'],
                'Taj Mahal Palace Restaurant': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Live Music', 'Private Dining', 'Outdoor Seating', 'Takeaway'],
                'Marriott Dining Room': ['Free WiFi', 'Air Conditioning', 'Parking', 'Bar', 'Private Dining', 'Home Delivery', 'Takeaway'],
                'Imperial Spice': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Live Music', 'Private Dining', 'Outdoor Seating', 'Takeaway'],
                'Leela Gourmet': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Private Dining', 'Outdoor Seating', 'Takeaway'],
                'Taj Lands End Dining': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Private Butler', 'Outdoor Seating'],
                'The Oberoi Grill': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Private Butler', 'Golf Access'],
                'Ritz-Carlton Fine Dining': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Private Butler', 'Club Lounge'],
                'Japanese Garden': ['Free WiFi', 'Air Conditioning', 'Valet Parking', 'Bar', 'Private Dining', 'Outdoor Seating', 'Takeaway']
            }
            
            for restaurant in restaurants:
                restaurant_name = restaurant['restaurant_name']
                restaurant_id = restaurant['id']
                
                if restaurant_name in amenity_mapping:
                    for amenity_name in amenity_mapping[restaurant_name]:
                        # Find amenity ID
                        amenity_id = next((a['id'] for a in amenities if a['amenity_name'] == amenity_name), None)
                        if amenity_id:
                            cur.execute("""
                                INSERT IGNORE INTO restaurant_amenities (restaurant_id, amenity_id)
                                VALUES (%s, %s)
                            """, [restaurant_id, amenity_id])
            
            conn.commit()
            
            print("✅ Sample restaurants populated successfully!")
            print(f"\n📊 Summary:")
            print(f"   - Total restaurants: {len(sample_restaurants)}")
            
            # Show breakdown by price range
            cur.execute("SELECT price_range, COUNT(*) as count FROM meal_restaurants GROUP BY price_range")
            price_ranges = cur.fetchall()
            
            print(f"   - By Price Range:")
            for pr in price_ranges:
                print(f"     • {pr['price_range'].title()}: {pr['count']} restaurants")
            
            # Show breakdown by cuisine
            cur.execute("SELECT cuisine_type, COUNT(*) as count FROM meal_restaurants GROUP BY cuisine_type")
            cuisines = cur.fetchall()
            
            print(f"   - By Cuisine Type:")
            for cuisine in cuisines:
                print(f"     • {cuisine['cuisine_type'].title()}: {cuisine['count']} restaurants")
            
            # Show some sample prices
            cur.execute("SELECT restaurant_name, price_range, lunch_price, dinner_price FROM meal_restaurants ORDER BY lunch_price")
            restaurants_with_prices = cur.fetchall()
            
            print(f"\n💰 Sample Meal Prices:")
            for restaurant in restaurants_with_prices[:6]:  # Show first 6
                print(f"   - {restaurant['restaurant_name']} ({restaurant['price_range']}): Lunch ₹{restaurant['lunch_price']:.0f}, Dinner ₹{restaurant['dinner_price']:.0f}")
            
    except Exception as e:
        print(f"❌ Error populating restaurants: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    populate_meal_restaurants()
