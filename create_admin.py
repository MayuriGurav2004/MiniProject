#!/usr/bin/env python3
"""
Script to create an admin user for Trip Expenses Tracker
"""

from werkzeug.security import generate_password_hash
import models

def create_admin_user():
    """Create admin user with default credentials"""
    
    # Admin credentials
    admin_email = 'admin@triptracker.com'
    admin_password = 'admin123'
    admin_name = 'Administrator'
    
    try:
        # Check if admin already exists
        existing_admin = models.get_user_by_email(admin_email)
        if existing_admin:
            print(f'✅ Admin user already exists!')
            print(f'   Email: {admin_email}')
            print(f'   Role: {existing_admin["role"]}')
        else:
            # Create new admin user
            hashed_password = generate_password_hash(admin_password)
            models.create_user(admin_name, admin_email, hashed_password, 'admin')
            print('✅ Admin user created successfully!')
            print(f'   Email: {admin_email}')
            print(f'   Password: {admin_password}')
            print(f'   Role: admin')
        
        print('\n🔗 Admin Access URLs:')
        print('   Login: http://127.0.0.1:3000/admin/login')
        print('   Dashboard: http://127.0.0.1:3000/admin/dashboard')
        print('   Hotel Bookings: http://127.0.0.1:3000/admin/hotel-bookings')
        print('   Analytics: http://127.0.0.1:3000/admin/analytics')
        
        print('\n⚠️  IMPORTANT: Change the default password after first login!')
        
    except Exception as e:
        print(f'❌ Error creating admin user: {e}')
        print('\n🔧 Troubleshooting:')
        print('   1. Ensure MySQL database is running')
        print('   2. Check database connection in config.py')
        print('   3. Verify users table exists in database')

if __name__ == "__main__":
    create_admin_user()
