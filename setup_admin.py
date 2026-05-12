"""
Run ONCE after creating database 'smart_trip_db' in phpMyAdmin.
Usage: python setup_admin.py
"""
import pymysql
from werkzeug.security import generate_password_hash

DB = dict(host='localhost', user='root', password='', cursorclass=pymysql.cursors.DictCursor)

def setup():
    # Create DB if not exists
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS smart_trip_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    conn.commit(); cur.close(); conn.close()

    DB['database'] = 'smart_trip_db'
    conn = pymysql.connect(**DB)
    cur = conn.cursor()

    tables = [
        """CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL,
            email VARCHAR(120) NOT NULL UNIQUE, password VARCHAR(255) NOT NULL,
            phone VARCHAR(20), role ENUM('admin','user') DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""",
        """CREATE TABLE IF NOT EXISTS trips (
            id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL,
            title VARCHAR(150) NOT NULL, start_location VARCHAR(150) NOT NULL,
            end_location VARCHAR(150) NOT NULL, start_date DATE NOT NULL,
            end_date DATE NOT NULL, total_budget DECIMAL(12,2) NOT NULL DEFAULT 0.00,
            total_spent DECIMAL(12,2) NOT NULL DEFAULT 0.00,
            status ENUM('planned','active','completed','cancelled') DEFAULT 'planned',
            notes TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS participants (
            id INT AUTO_INCREMENT PRIMARY KEY, trip_id INT NOT NULL,
            name VARCHAR(100) NOT NULL, email VARCHAR(120), phone VARCHAR(20),
            contribution DECIMAL(12,2) DEFAULT 0.00,
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS visit_places (
            id INT AUTO_INCREMENT PRIMARY KEY, trip_id INT NOT NULL,
            place_name VARCHAR(150) NOT NULL, description TEXT,
            tourist_spots TEXT, estimated_cost DECIMAL(10,2) DEFAULT 0.00,
            visit_order INT DEFAULT 1, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS hotels (
            id INT AUTO_INCREMENT PRIMARY KEY, place_name VARCHAR(150) NOT NULL,
            hotel_name VARCHAR(150) NOT NULL, price_per_night DECIMAL(10,2) NOT NULL,
            rating DECIMAL(2,1) DEFAULT 0.0, facilities TEXT, address VARCHAR(255),
            image_url VARCHAR(255), is_active TINYINT(1) DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""",
        """CREATE TABLE IF NOT EXISTS bookings (
            id INT AUTO_INCREMENT PRIMARY KEY, trip_id INT NOT NULL,
            user_id INT NOT NULL, hotel_id INT NOT NULL,
            check_in DATE NOT NULL, check_out DATE NOT NULL,
            nights INT NOT NULL DEFAULT 1, total_cost DECIMAL(10,2) NOT NULL,
            status ENUM('pending','confirmed','cancelled') DEFAULT 'confirmed',
            booked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (hotel_id) REFERENCES hotels(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY, trip_id INT NOT NULL,
            category VARCHAR(100) NOT NULL, description TEXT,
            amount DECIMAL(12,2) NOT NULL, expense_date DATE NOT NULL,
            paid_by VARCHAR(100),
            budget_status ENUM('approved','rejected') DEFAULT 'approved',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS notifications (
            id INT AUTO_INCREMENT PRIMARY KEY, trip_id INT NOT NULL,
            user_id INT NOT NULL, message TEXT NOT NULL,
            is_read TINYINT(1) DEFAULT 0,
            notif_type ENUM('settlement','budget_alert','trip_complete','general') DEFAULT 'general',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE)""",
        """CREATE TABLE IF NOT EXISTS contact_messages (
            id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL,
            email VARCHAR(120) NOT NULL, subject VARCHAR(150) NOT NULL,
            message TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""",
        """CREATE TABLE IF NOT EXISTS feedback (
            id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL,
            rating INT, feedback_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE)""",
    ]

    for sql in tables:
        cur.execute(sql)
    print("✅ All tables created.")

    # Admin account
    hashed = generate_password_hash('admin123')
    try:
        cur.execute("INSERT INTO users(name,email,password,role) VALUES(%s,%s,%s,'admin')",
                    ('Admin','admin@tripmanager.com', hashed))
        print("✅ Admin created:  admin@tripmanager.com / admin123")
    except pymysql.err.IntegrityError:
        cur.execute("UPDATE users SET password=%s WHERE email='admin@tripmanager.com'",[hashed])
        print("✅ Admin password updated.")

    # Sample hotels
    cur.execute("SELECT COUNT(*) as cnt FROM hotels")
    if cur.fetchone()['cnt'] == 0:
        hotels = [
            ('Mumbai','The Taj Mahal Palace',25000,5.0,'Pool,Spa,WiFi,Restaurant,Gym','Apollo Bunder, Mumbai'),
            ('Mumbai','ITC Grand Central',8500,4.5,'WiFi,Restaurant,Bar,Gym','Dr B Ambedkar Road, Mumbai'),
            ('Mumbai','Hotel Residency',2500,3.5,'WiFi,AC,Restaurant','D.N. Road Fort, Mumbai'),
            ('Mumbai','Backpacker Panda Hostel',800,3.0,'WiFi,Common Area,Locker','Colaba, Mumbai'),
            ('Delhi','The Imperial',18000,5.0,'Pool,Spa,WiFi,Heritage Restaurant','Janpath, New Delhi'),
            ('Delhi','Radisson Blu Delhi',7500,4.5,'WiFi,Pool,Gym,Restaurant','NH-8, Delhi'),
            ('Delhi','Hotel Broadway',3000,3.5,'WiFi,AC,Restaurant','Asaf Ali Road, Delhi'),
            ('Goa','Taj Exotica Resort',22000,5.0,'Private Beach,Pool,Spa,Restaurants','Benaulim, South Goa'),
            ('Goa','Novotel Goa Resort',7000,4.0,'Pool,WiFi,Restaurant,Beach Access','Dona Paula, Goa'),
            ('Goa','Sea Shell Guesthouse',1800,3.0,'WiFi,Breakfast,Garden','Baga Beach Road, Goa'),
            ('Jaipur','Rambagh Palace',35000,5.0,'Heritage Palace,Pool,Spa,Fine Dining','Bhawani Singh Road, Jaipur'),
            ('Jaipur','Holiday Inn Jaipur',6500,4.0,'Pool,WiFi,Gym,Restaurant','Amer Road, Jaipur'),
            ('Jaipur','Pearl Palace Heritage',2200,4.0,'WiFi,Rooftop,Breakfast','Hari Kishan Somani Road, Jaipur'),
            ('Agra','ITC Mughal Agra',12000,5.0,'Pool,Spa,Mughal Gardens,Restaurant','Taj Nagri, Agra'),
            ('Agra','Hotel Atulyaa Taj',4500,4.0,'Taj View,WiFi,Restaurant','Fatehabad Road, Agra'),
            ('Manali','The Himalayan Resort',9000,4.5,'Mountain View,Spa,Restaurant','Manu Temple Road, Manali'),
            ('Manali','Snow Valley Resorts',4500,4.0,'Mountain View,WiFi,Restaurant','Old Manali Road'),
            ('Manali','Zostel Manali',900,3.5,'WiFi,Common Kitchen,Events','Old Manali'),
            ('Lonavala','Fariyas Resort',8500,4.5,'Pool,Valley View,Restaurant','Frichley Hill, Lonavala'),
            ('Lonavala','Rhythm Lonavala',3500,3.5,'WiFi,Pool,Restaurant','Pune-Mumbai Highway'),
            ('Shimla','Hotel Willow Banks',5500,4.0,'Mountain View,WiFi,Restaurant','Chhota Shimla'),
            ('Shimla','Zostel Shimla',950,3.5,'WiFi,Common Room,Events','Jakhu, Shimla'),
            ('Rishikesh','Atali Ganga',8000,4.5,'River View,Yoga,Restaurant','Byasi, Rishikesh'),
            ('Rishikesh','Zostel Rishikesh',850,3.5,'WiFi,Common Kitchen,Yoga','Laxman Jhula, Rishikesh'),
            ('Udaipur','Taj Lake Palace',38000,5.0,'Lake View,Pool,Spa,Heritage','Pichola Lake, Udaipur'),
            ('Udaipur','Hotel Mahendra Prakash',3500,3.5,'City View,WiFi,Restaurant','Outside Chand Pol, Udaipur'),
        ]
        cur.executemany(
            "INSERT INTO hotels(place_name,hotel_name,price_per_night,rating,facilities,address) VALUES(%s,%s,%s,%s,%s,%s)",
            hotels)
        print(f"✅ {len(hotels)} sample hotels inserted.")

    conn.commit(); cur.close(); conn.close()
    print("\n🚀 Setup complete!")
    print("   Admin:  admin@tripmanager.com  /  admin123")
    print("   Run:    python app.py")
    print("   Open:   http://localhost:3000")

if __name__ == '__main__':
    setup()
