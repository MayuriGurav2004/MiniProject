#!/usr/bin/env python3
"""
Create comprehensive meal booking database structure similar to hotel booking system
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

def create_meal_booking_database():
    """Create comprehensive meal booking database structure"""
    conn = get_connection()
    
    try:
        with conn.cursor() as cur:
            print("🏗️ Creating comprehensive meal booking database structure...")
            
            # 1. MEAL_RESTAURANTS table (similar to HOTELS)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_restaurants (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_name VARCHAR(255) NOT NULL,
                    cuisine_type ENUM('indian', 'chinese', 'italian', 'mexican', 'continental', 'thai', 'japanese', 'fusion') NOT NULL,
                    location VARCHAR(255) NOT NULL,
                    city VARCHAR(100) NOT NULL,
                    state VARCHAR(100),
                    country VARCHAR(100) DEFAULT 'India',
                    rating DECIMAL(3,2) DEFAULT 0.0,
                    price_range ENUM('budget', 'moderate', 'expensive', 'luxury') NOT NULL,
                    average_meal_price DECIMAL(10,2) DEFAULT 0.00,
                    lunch_price DECIMAL(10,2) DEFAULT 0.00,
                    dinner_price DECIMAL(10,2) DEFAULT 0.00,
                    speciality_dishes TEXT,
                    facilities TEXT,
                    seating_capacity INT DEFAULT 100,
                    lunch_capacity INT DEFAULT 50,
                    dinner_capacity INT DEFAULT 50,
                    contact_phone VARCHAR(20),
                    contact_email VARCHAR(120),
                    website VARCHAR(255),
                    opening_hours VARCHAR(100),
                    dress_code VARCHAR(100),
                    parking_available BOOLEAN DEFAULT TRUE,
                    outdoor_seating BOOLEAN DEFAULT FALSE,
                    delivery_available BOOLEAN DEFAULT TRUE,
                    takeout_available BOOLEAN DEFAULT TRUE,
                    reservation_required BOOLEAN DEFAULT TRUE,
                    image_url VARCHAR(255),
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # 2. MEAL_CATEGORIES table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_categories (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    category_name VARCHAR(100) NOT NULL UNIQUE,
                    description TEXT,
                    icon VARCHAR(50),
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # 3. MEAL_MENUS table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_menus (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    category_id INT NOT NULL,
                    item_name VARCHAR(255) NOT NULL,
                    description TEXT,
                    price DECIMAL(10,2) NOT NULL,
                    is_vegetarian BOOLEAN DEFAULT FALSE,
                    is_vegan BOOLEAN DEFAULT FALSE,
                    is_gluten_free BOOLEAN DEFAULT FALSE,
                    allergens TEXT,
                    preparation_time INT DEFAULT 30,
                    is_available BOOLEAN DEFAULT TRUE,
                    is_special BOOLEAN DEFAULT FALSE,
                    image_url VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    FOREIGN KEY (category_id) REFERENCES meal_categories(id) ON DELETE CASCADE
                )
            """)
            
            # 4. MEAL_PACKAGES table (similar to room types)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_packages (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    package_name VARCHAR(255) NOT NULL,
                    description TEXT,
                    package_type ENUM('buffet', 'ala_carte', 'set_menu', 'combo', 'thali') NOT NULL,
                    meal_type ENUM('breakfast', 'lunch', 'dinner', 'brunch', 'high_tea') NOT NULL,
                    price_per_person DECIMAL(10,2) NOT NULL,
                    original_price DECIMAL(10,2),
                    max_guests INT DEFAULT 10,
                    min_guests INT DEFAULT 1,
                    includes_drinks BOOLEAN DEFAULT FALSE,
                    includes_dessert BOOLEAN DEFAULT FALSE,
                    dishes_included TEXT,
                    special_features TEXT,
                    availability_days VARCHAR(50),
                    time_slots VARCHAR(200),
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE
                )
            """)
            
            # 5. MEAL_REVIEWS table (similar to hotel reviews)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_reviews (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    user_id INT NOT NULL,
                    booking_id INT,
                    rating DECIMAL(3,2) NOT NULL CHECK (rating >= 1 AND rating <= 5),
                    review_title VARCHAR(255),
                    review_text TEXT,
                    food_quality INT CHECK (food_quality >= 1 AND food_quality <= 5),
                    service_quality INT CHECK (service_quality >= 1 AND service_quality <= 5),
                    ambiance INT CHECK (ambiance >= 1 AND ambiance <= 5),
                    value_for_money INT CHECK (value_for_money >= 1 AND value_for_money <= 5),
                    would_recommend BOOLEAN DEFAULT TRUE,
                    images TEXT,
                    helpful_count INT DEFAULT 0,
                    is_verified BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (booking_id) REFERENCES meal_bookings(id) ON DELETE SET NULL
                )
            """)
            
            # 6. MEAL_AMENITIES table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_amenities (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    amenity_name VARCHAR(100) NOT NULL UNIQUE,
                    icon VARCHAR(50),
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # 7. RESTAURANT_AMENITIES table (junction table)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS restaurant_amenities (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    amenity_id INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    FOREIGN KEY (amenity_id) REFERENCES meal_amenities(id) ON DELETE CASCADE,
                    UNIQUE KEY unique_restaurant_amenity (restaurant_id, amenity_id)
                )
            """)
            
            # 8. MEAL_BOOKING_REQUESTS table (for pending bookings)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_booking_requests (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    restaurant_id INT NOT NULL,
                    package_id INT,
                    meal_type ENUM('breakfast', 'lunch', 'dinner', 'brunch', 'high_tea') NOT NULL,
                    booking_date DATE NOT NULL,
                    preferred_time TIME,
                    number_of_guests INT NOT NULL,
                    special_requests TEXT,
                    dietary_restrictions TEXT,
                    occasion VARCHAR(100),
                    expected_price DECIMAL(10,2),
                    status ENUM('pending', 'quoted', 'confirmed', 'cancelled', 'completed') DEFAULT 'pending',
                    quoted_price DECIMAL(10,2),
                    admin_notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    FOREIGN KEY (package_id) REFERENCES meal_packages(id) ON DELETE SET NULL
                )
            """)
            
            # 9. MEAL_BOOKING_MODIFICATIONS table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_booking_modifications (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    booking_id INT NOT NULL,
                    user_id INT NOT NULL,
                    modification_type ENUM('date_change', 'time_change', 'guest_count', 'special_request', 'cancellation') NOT NULL,
                    original_value TEXT,
                    new_value TEXT,
                    reason TEXT,
                    status ENUM('pending', 'approved', 'rejected', 'completed') DEFAULT 'pending',
                    admin_notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (booking_id) REFERENCES meal_bookings(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            # 10. MEAL_ANALYTICS table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_analytics (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    date DATE NOT NULL,
                    meal_type ENUM('breakfast', 'lunch', 'dinner', 'brunch', 'high_tea') NOT NULL,
                    total_bookings INT DEFAULT 0,
                    total_guests INT DEFAULT 0,
                    total_revenue DECIMAL(12,2) DEFAULT 0.00,
                    average_rating DECIMAL(3,2) DEFAULT 0.00,
                    cancellation_count INT DEFAULT 0,
                    no_show_count INT DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE
                )
            """)
            
            # 11. MEAL_PROMOTIONS table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_promotions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    promotion_name VARCHAR(255) NOT NULL,
                    description TEXT,
                    promotion_type ENUM('discount', 'buy_one_get_one', 'combo_deal', 'happy_hours', 'seasonal_offer') NOT NULL,
                    discount_percentage DECIMAL(5,2),
                    discount_amount DECIMAL(10,2),
                    min_order_amount DECIMAL(10,2),
                    max_discount_amount DECIMAL(10,2),
                    applicable_meals VARCHAR(100),
                    valid_from DATE NOT NULL,
                    valid_to DATE NOT NULL,
                    days_of_week VARCHAR(50),
                    time_slots VARCHAR(200),
                    usage_limit INT,
                    usage_count INT DEFAULT 0,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE
                )
            """)
            
            # 12. MEAL_FAVORITES table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_favorites (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    restaurant_id INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    UNIQUE KEY unique_user_restaurant (user_id, restaurant_id)
                )
            """)
            
            # 13. MEAL_WAITLIST table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS meal_waitlist (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    restaurant_id INT NOT NULL,
                    user_id INT NOT NULL,
                    meal_type ENUM('breakfast', 'lunch', 'dinner', 'brunch', 'high_tea') NOT NULL,
                    preferred_date DATE NOT NULL,
                    preferred_time TIME,
                    number_of_guests INT NOT NULL,
                    special_requests TEXT,
                    status ENUM('waiting', 'notified', 'booked', 'cancelled') DEFAULT 'waiting',
                    notified_at TIMESTAMP NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (restaurant_id) REFERENCES meal_restaurants(id) ON DELETE CASCADE,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            # Insert default meal categories
            categories = [
                ('Appetizers', 'Starters and small bites', 'utensils'),
                ('Main Course', 'Primary dishes', 'drumstick-bite'),
                ('Desserts', 'Sweet endings', 'ice-cream'),
                ('Beverages', 'Drinks and refreshments', 'glass'),
                ('Soups', 'Hot and cold soups', 'bowl'),
                ('Salads', 'Fresh and healthy', 'leaf'),
                ('Breads', 'Various breads', 'bread'),
                ('Rice', 'Rice dishes', 'rice'),
                ('Seafood', 'Ocean delights', 'fish'),
                ('Vegetarian', 'Plant-based options', 'leaf'),
                ('Non-Vegetarian', 'Meat dishes', 'drumstick-bite')
            ]
            
            for category in categories:
                cur.execute("""
                    INSERT IGNORE INTO meal_categories (category_name, description, icon, is_active)
                    VALUES (%s, %s, %s, 1)
                """, category)
            
            # Insert default meal amenities
            amenities = [
                ('Free WiFi', 'wifi', 'Wireless internet access'),
                ('Air Conditioning', 'snowflake', 'Climate controlled environment'),
                ('Parking', 'car', 'On-site parking available'),
                ('Bar', 'cocktail', 'Alcoholic beverages served'),
                ('Live Music', 'music', 'Live entertainment'),
                ('Kids Menu', 'child', 'Special menu for children'),
                ('Private Dining', 'users', 'Private rooms available'),
                ('Outdoor Seating', 'tree', 'Al fresco dining'),
                ('Wheelchair Accessible', 'wheelchair', 'Accessible for disabled guests'),
                ('Pet Friendly', 'paw', 'Pets allowed'),
                ('Valet Parking', 'key', 'Valet service available'),
                ('Buffet', 'utensils', 'Buffet service available'),
                ('Home Delivery', 'truck', 'Food delivery service'),
                ('Takeaway', 'bag', 'Takeout available'),
                ('Catering', 'catering', 'Catering services'),
                ('Banquet Hall', 'building', 'Event hosting facility')
            ]
            
            for amenity in amenities:
                cur.execute("""
                    INSERT IGNORE INTO meal_amenities (amenity_name, icon, description)
                    VALUES (%s, %s, %s)
                """, amenity)
            
            conn.commit()
            
            print("✅ Comprehensive meal booking database created successfully!")
            print("\n📊 Database Tables Created:")
            tables = [
                "meal_restaurants",
                "meal_categories", 
                "meal_menus",
                "meal_packages",
                "meal_reviews",
                "meal_amenities",
                "restaurant_amenities",
                "meal_booking_requests",
                "meal_booking_modifications",
                "meal_analytics",
                "meal_promotions",
                "meal_favorites",
                "meal_waitlist"
            ]
            
            for table in tables:
                print(f"   ✓ {table}")
            
            print(f"\n📝 Default Data Added:")
            print(f"   ✓ {len(categories)} meal categories")
            print(f"   ✓ {len(amenities)} meal amenities")
            
    except Exception as e:
        print(f"❌ Error creating meal booking database: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    create_meal_booking_database()
