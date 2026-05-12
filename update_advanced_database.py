#!/usr/bin/env python3
"""
Advanced Database Schema Update Script
Run this script to update the database with advanced features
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

def update_advanced_database():
    """Update database schema with advanced features"""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Read and execute the schema update script
            with open('database/advanced_schema_update.sql', 'r') as f:
                sql_script = f.read()
            
            # Split script into individual statements
            statements = [stmt.strip() for stmt in sql_script.split(';') if stmt.strip()]
            
            for statement in statements:
                if statement:
                    print(f"Executing: {statement[:50]}...")
                    cur.execute(statement)
            
        conn.commit()
        print("\n✅ Advanced database schema updated successfully!")
        print("\n📊 New tables added:")
        print("- visit_places: Travel destinations and waypoints")
        print("- hotels: Hotel information and pricing")
        print("- hotel_bookings: Hotel booking management")
        print("- notifications: User notification system")
        print("- budget_violations: Budget violation tracking")
        print("- trip_settlements: Participant settlement tracking")
        print("\n🔧 Enhanced features:")
        print("- Automatic budget calculations")
        print("- Budget status tracking")
        print("- Trip status management")
        print("- Sample hotel data inserted")
        print("- Performance optimization indexes")
        print("- Reporting views created")
        
    except Exception as e:
        conn.rollback()
        print(f"❌ Error updating database: {e}")
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    print("🚀 Starting advanced database schema update...")
    update_advanced_database()
    print("✅ Advanced update completed!")
