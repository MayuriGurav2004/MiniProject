#!/usr/bin/env python3
"""
Database Schema Update Script
Run this script to update the database with new tables for participant management and expense sharing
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

def update_database():
    """Update database schema with new tables"""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            print("Creating trip_participants table...")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS trip_participants (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    trip_id INT NOT NULL,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL,
                    phone VARCHAR(20),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (trip_id) REFERENCES trips(id) ON DELETE CASCADE
                )
            """)
            
            print("Creating expense_shares table...")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS expense_shares (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    expense_id INT NOT NULL,
                    participant_id INT NOT NULL,
                    amount DECIMAL(10,2) NOT NULL,
                    share_type ENUM('equal', 'custom') DEFAULT 'equal',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (expense_id) REFERENCES expenses(id) ON DELETE CASCADE,
                    FOREIGN KEY (participant_id) REFERENCES trip_participants(id) ON DELETE CASCADE
                )
            """)
            
            print("Updating expenses table...")
            # Check if paid_by column exists
            cur.execute("SHOW COLUMNS FROM expenses LIKE 'paid_by'")
            if not cur.fetchone():
                cur.execute("ALTER TABLE expenses ADD COLUMN paid_by INT NULL AFTER expense_date")
                print("Added paid_by column to expenses table")
            
            # Check if split_type column exists
            cur.execute("SHOW COLUMNS FROM expenses LIKE 'split_type'")
            if not cur.fetchone():
                cur.execute("ALTER TABLE expenses ADD COLUMN split_type ENUM('equal', 'custom') DEFAULT 'equal' AFTER paid_by")
                print("Added split_type column to expenses table")
            
            # Add foreign key constraint if not exists
            try:
                cur.execute("""
                    ALTER TABLE expenses 
                    ADD CONSTRAINT fk_expenses_paid_by 
                    FOREIGN KEY (paid_by) REFERENCES trip_participants(id) ON DELETE SET NULL
                """)
                print("Added foreign key constraint for paid_by")
            except pymysql.err.OperationalError as e:
                if "Duplicate key name" in str(e):
                    print("Foreign key constraint already exists")
                else:
                    raise e
            
            print("Creating indexes...")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_trip_participants_trip_id ON trip_participants(trip_id)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_expense_shares_expense_id ON expense_shares(expense_id)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_expense_shares_participant_id ON expense_shares(participant_id)")
            
        conn.commit()
        print("\nDatabase schema updated successfully!")
        print("New tables added:")
        print("- trip_participants: Stores trip participants information")
        print("- expense_shares: Stores expense sharing details")
        print("New columns added to expenses table:")
        print("- paid_by: References who paid for the expense")
        print("- split_type: How the expense should be split (equal/custom)")
        
    except Exception as e:
        conn.rollback()
        print(f"Error updating database: {e}")
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    print("Starting database schema update...")
    update_database()
    print("Update completed!")
