import pymysql
import pymysql.cursors
from config import Config

def get_connection():
    return pymysql.connect(
        host=Config.MYSQL_HOST, user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD, database=Config.MYSQL_DB,
        cursorclass=pymysql.cursors.DictCursor, autocommit=False
    )

# ══ USERS ═══════════════════════════════════════════════════
def get_user_by_email(email):
    conn = get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM users WHERE email=%s",[email]); r=c.fetchone()
    conn.close(); return r

def get_user_by_id(uid):
    conn = get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM users WHERE id=%s",[uid]); r=c.fetchone()
    conn.close(); return r

def create_user(name,email,pw,role='user',phone=''):
    conn=get_connection()
    with conn.cursor() as c: c.execute("INSERT INTO users(name,email,password,role,phone) VALUES(%s,%s,%s,%s,%s)",(name,email,pw,role,phone))
    conn.commit(); conn.close()

def get_all_users():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM users ORDER BY created_at DESC"); r=c.fetchall()
    conn.close(); return r

def delete_user(uid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM users WHERE id=%s",[uid])
    conn.commit(); conn.close()

def count_users():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM users WHERE role='user'"); r=c.fetchone()
    conn.close(); return r['cnt']

def update_user_password(uid, pw_hash):
    conn=get_connection()
    with conn.cursor() as c: c.execute("UPDATE users SET password=%s WHERE id=%s",(pw_hash,uid))
    conn.commit(); conn.close()

# ══ TRIPS ════════════════════════════════════════════════════
def create_trip(user_id,title,start_loc,end_loc,start_date,end_date,budget,notes=''):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO trips(user_id,title,start_location,end_location,start_date,end_date,total_budget,notes) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",
                  (user_id,title,start_loc,end_loc,start_date,end_date,budget,notes))
    conn.commit(); conn.close()

def get_trips_by_user(uid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM trips WHERE user_id=%s ORDER BY start_date DESC",[uid]); r=c.fetchall()
    conn.close(); return r

def get_trip_by_id(tid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM trips WHERE id=%s",[tid]); r=c.fetchone()
    conn.close(); return r

def update_trip(tid,title,start_loc,end_loc,start_date,end_date,budget,notes,status):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("UPDATE trips SET title=%s,start_location=%s,end_location=%s,start_date=%s,end_date=%s,total_budget=%s,notes=%s,status=%s WHERE id=%s",
                  (title,start_loc,end_loc,start_date,end_date,budget,notes,status,tid))
    conn.commit(); conn.close()

def update_trip_spent(tid):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("UPDATE trips SET total_spent=(SELECT COALESCE(SUM(amount),0) FROM expenses WHERE trip_id=%s AND budget_status='approved') WHERE id=%s",(tid,tid))
    conn.commit(); conn.close()

def delete_trip(tid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM trips WHERE id=%s",[tid])
    conn.commit(); conn.close()

def get_all_trips():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT t.*,u.name as user_name FROM trips t JOIN users u ON t.user_id=u.id ORDER BY t.created_at DESC")
        r=c.fetchall()
    conn.close(); return r

def count_trips():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM trips"); r=c.fetchone()
    conn.close(); return r['cnt']

def get_remaining_budget(tid):
    trip=get_trip_by_id(tid)
    if not trip: return 0
    return float(trip['total_budget']) - float(trip['total_spent'])

# ══ PARTICIPANTS ══════════════════════════════════════════════
def add_participant(trip_id,name,email,phone):
    conn=get_connection()
    with conn.cursor() as c: c.execute("INSERT INTO participants(trip_id,name,email,phone) VALUES(%s,%s,%s,%s)",(trip_id,name,email,phone))
    conn.commit(); conn.close()

def get_participants(trip_id):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM participants WHERE trip_id=%s ORDER BY joined_at",[trip_id]); r=c.fetchall()
    conn.close(); return r

def delete_participant(pid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM participants WHERE id=%s",[pid])
    conn.commit(); conn.close()

def count_participants(trip_id):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM participants WHERE trip_id=%s",[trip_id]); r=c.fetchone()
    conn.close(); return r['cnt']

def update_participant_contribution(pid, amount):
    conn=get_connection()
    with conn.cursor() as c: c.execute("UPDATE participants SET contribution=%s WHERE id=%s",(amount,pid))
    conn.commit(); conn.close()

# ══ VISIT PLACES ══════════════════════════════════════════════
def add_visit_place(trip_id,place_name,description,tourist_spots,estimated_cost,visit_order):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO visit_places(trip_id,place_name,description,tourist_spots,estimated_cost,visit_order) VALUES(%s,%s,%s,%s,%s,%s)",
                  (trip_id,place_name,description,tourist_spots,estimated_cost,visit_order))
    conn.commit(); conn.close()

def get_visit_places(trip_id):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM visit_places WHERE trip_id=%s ORDER BY visit_order",[trip_id]); r=c.fetchall()
    conn.close(); return r

def delete_visit_place(vpid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM visit_places WHERE id=%s",[vpid])
    conn.commit(); conn.close()

def get_all_visit_places():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT vp.*,t.title as trip_title,u.name as user_name FROM visit_places vp JOIN trips t ON vp.trip_id=t.id JOIN users u ON t.user_id=u.id ORDER BY vp.created_at DESC")
        r=c.fetchall()
    conn.close(); return r

# ══ HOTELS ════════════════════════════════════════════════════
def get_hotels_by_place(place, max_price=None):
    conn=get_connection()
    with conn.cursor() as c:
        if max_price:
            c.execute("SELECT * FROM hotels WHERE LOWER(place_name) LIKE %s AND price_per_night<=%s AND is_active=1 ORDER BY rating DESC",
                      (f'%{place.lower()}%', max_price))
        else:
            c.execute("SELECT * FROM hotels WHERE LOWER(place_name) LIKE %s AND is_active=1 ORDER BY rating DESC",
                      [f'%{place.lower()}%'])
        r=c.fetchall()
    conn.close(); return r

def get_all_hotels():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM hotels ORDER BY place_name,rating DESC"); r=c.fetchall()
    conn.close(); return r

def get_hotel_by_id(hid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM hotels WHERE id=%s",[hid]); r=c.fetchone()
    conn.close(); return r

def add_hotel(place_name,hotel_name,price,rating,facilities,address):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO hotels(place_name,hotel_name,price_per_night,rating,facilities,address) VALUES(%s,%s,%s,%s,%s,%s)",
                  (place_name,hotel_name,price,rating,facilities,address))
    conn.commit(); conn.close()

def update_hotel(hid,place_name,hotel_name,price,rating,facilities,address,is_active):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("UPDATE hotels SET place_name=%s,hotel_name=%s,price_per_night=%s,rating=%s,facilities=%s,address=%s,is_active=%s WHERE id=%s",
                  (place_name,hotel_name,price,rating,facilities,address,is_active,hid))
    conn.commit(); conn.close()

def delete_hotel(hid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM hotels WHERE id=%s",[hid])
    conn.commit(); conn.close()

def count_hotels():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM hotels WHERE is_active=1"); r=c.fetchone()
    conn.close(); return r['cnt']

# ══ BOOKINGS ══════════════════════════════════════════════════
def create_booking(trip_id,user_id,hotel_id,check_in,check_out,nights,total_cost):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO bookings(trip_id,user_id,hotel_id,check_in,check_out,nights,total_cost) VALUES(%s,%s,%s,%s,%s,%s,%s)",
                  (trip_id,user_id,hotel_id,check_in,check_out,nights,total_cost))
    conn.commit(); conn.close()

def get_bookings_by_trip(trip_id):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT b.*,h.hotel_name,h.place_name,h.facilities FROM bookings b JOIN hotels h ON b.hotel_id=h.id WHERE b.trip_id=%s ORDER BY b.booked_at DESC",[trip_id])
        r=c.fetchall()
    conn.close(); return r

def get_all_bookings():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT b.*,h.hotel_name,h.place_name,t.title as trip_title,u.name as user_name FROM bookings b JOIN hotels h ON b.hotel_id=h.id JOIN trips t ON b.trip_id=t.id JOIN users u ON b.user_id=u.id ORDER BY b.booked_at DESC")
        r=c.fetchall()
    conn.close(); return r

def cancel_booking(bid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("UPDATE bookings SET status='cancelled' WHERE id=%s",[bid])
    conn.commit(); conn.close()

# ══ EXPENSES ══════════════════════════════════════════════════
def add_expense(trip_id, category, description, amount, expense_date, paid_by):
    trip = get_trip_by_id(trip_id)
    remaining = float(trip['total_budget']) - float(trip['total_spent'])
    status = 'approved' if float(amount) <= remaining else 'rejected'
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO expenses(trip_id,category,description,amount,expense_date,paid_by,budget_status) VALUES(%s,%s,%s,%s,%s,%s,%s)",
                  (trip_id,category,description,amount,expense_date,paid_by,status))
    conn.commit(); conn.close()
    if status == 'approved':
        update_trip_spent(trip_id)
    return status

def get_expenses_by_trip(trip_id):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT * FROM expenses WHERE trip_id=%s ORDER BY expense_date DESC",[trip_id])
        r=c.fetchall()
    conn.close(); return r

def get_expenses_by_user(uid, category=None):
    conn=get_connection()
    with conn.cursor() as c:
        if category:
            c.execute("SELECT e.*,t.title as trip_title,t.start_location,t.end_location FROM expenses e JOIN trips t ON e.trip_id=t.id WHERE t.user_id=%s AND e.category=%s AND e.budget_status='approved' ORDER BY e.expense_date DESC",(uid,category))
        else:
            c.execute("SELECT e.*,t.title as trip_title,t.start_location,t.end_location FROM expenses e JOIN trips t ON e.trip_id=t.id WHERE t.user_id=%s AND e.budget_status='approved' ORDER BY e.expense_date DESC",[uid])
        r=c.fetchall()
    conn.close(); return r

def delete_expense(eid):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT trip_id FROM expenses WHERE id=%s",[eid]); row=c.fetchone()
        c.execute("DELETE FROM expenses WHERE id=%s",[eid])
    conn.commit(); conn.close()
    if row: update_trip_spent(row['trip_id'])

def get_all_expenses():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT e.*,t.title as trip_title,u.name as user_name FROM expenses e JOIN trips t ON e.trip_id=t.id JOIN users u ON t.user_id=u.id ORDER BY e.expense_date DESC")
        r=c.fetchall()
    conn.close(); return r

def count_expenses():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM expenses WHERE budget_status='approved'"); r=c.fetchone()
    conn.close(); return r['cnt']

def count_rejected_expenses():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM expenses WHERE budget_status='rejected'"); r=c.fetchone()
    conn.close(); return r['cnt']

def get_user_category_totals(user_id):
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT e.category, SUM(e.amount) as total
            FROM expenses e
            JOIN trips t ON e.trip_id=t.id
            WHERE t.user_id=%s
            GROUP BY e.category
        """, [user_id])
        totals = cur.fetchall()
    conn.close()
    return totals

def get_trip_category_totals(trip_id):
    """Get expense totals by category for a trip"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT category, SUM(amount) as total, COUNT(*) as count
            FROM expenses 
            WHERE trip_id = %s 
            GROUP BY category
            ORDER BY total DESC
        """, [trip_id])
        category_totals = cur.fetchall()
    conn.close()
    return category_totals

# ─── Meal Booking Functions ──────────────────────────────────────────────

def create_meal_booking(trip_id, hotel_id, user_id, meal_type, booking_date, booking_time, number_of_guests, price_per_person, total_price, special_requests=None):
    """Create a new meal booking"""
    conn = get_connection()
    try:
        print(f"DEBUG: Creating meal booking with params:")
        print(f"  trip_id: {trip_id}")
        print(f"  hotel_id: {hotel_id}")
        print(f"  user_id: {user_id}")
        print(f"  meal_type: {meal_type}")
        print(f"  booking_date: {booking_date}")
        print(f"  booking_time: {booking_time}")
        print(f"  number_of_guests: {number_of_guests}")
        print(f"  price_per_person: {price_per_person}")
        print(f"  total_price: {total_price}")
        print(f"  special_requests: {special_requests}")
        
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO meal_bookings 
                (trip_id, hotel_id, user_id, meal_type, booking_date, booking_time, number_of_guests, price_per_person, total_price, special_requests)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, [trip_id, hotel_id, user_id, meal_type, booking_date, booking_time, number_of_guests, price_per_person, total_price, special_requests])
            
            booking_id = cur.lastrowid
            conn.commit()
            print(f"DEBUG: Successfully created meal booking with ID: {booking_id}")
        return booking_id
    except Exception as e:
        conn.rollback()
        print(f"ERROR: Failed to create meal booking: {e}")
        print(f"ERROR: Exception type: {type(e)}")
        import traceback
        print(f"ERROR: Traceback: {traceback.format_exc()}")
        return None
    finally:
        conn.close()

def get_meal_bookings_by_trip(trip_id):
    """Get all meal bookings for a trip"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT mb.*, h.hotel_name, h.address as hotel_location, h.level as hotel_level,
                   u.name as user_name
            FROM meal_bookings mb
            JOIN hotels h ON mb.hotel_id = h.id
            JOIN users u ON mb.user_id = u.id
            WHERE mb.trip_id = %s
            ORDER BY mb.booking_date, mb.booking_time
        """, [trip_id])
        bookings = cur.fetchall()
    conn.close()
    return bookings

def get_meal_bookings_by_user(user_id):
    """Get all meal bookings for a user"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT mb.*, h.hotel_name, h.address as hotel_location, h.level as hotel_level,
                   t.title as trip_title, t.end_location as trip_destination
            FROM meal_bookings mb
            JOIN hotels h ON mb.hotel_id = h.id
            JOIN trips t ON mb.trip_id = t.id
            WHERE mb.user_id = %s
            ORDER BY mb.booking_date DESC
        """, [user_id])
        bookings = cur.fetchall()
    conn.close()
    return bookings

def get_all_meal_bookings():
    """Get all meal bookings for admin"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT mb.*, r.restaurant_name, r.location as hotel_location, 'restaurant' as hotel_level,
                   u.name as user_name, u.email as user_email,
                   t.title as trip_title, t.end_location as trip_destination
            FROM meal_bookings mb
            JOIN meal_restaurants r ON mb.hotel_id = r.id
            JOIN users u ON mb.user_id = u.id
            JOIN trips t ON mb.trip_id = t.id
            ORDER BY mb.created_at DESC
        """, [])
        bookings = cur.fetchall()
    conn.close()
    return bookings

def get_hotels_by_level(level):
    """Get hotels by level classification"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM hotels WHERE level = %s ORDER BY name", [level])
        hotels = cur.fetchall()
    conn.close()
    return hotels

def get_meal_time_slots(hotel_id, meal_type, booking_date):
    """Get available time slots for a hotel and meal type"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT * FROM meal_time_slots 
            WHERE hotel_id = %s AND meal_type = %s AND is_active = TRUE
            ORDER BY start_time
        """, [hotel_id, meal_type])
        slots = cur.fetchall()
    conn.close()
    return slots

def get_restaurant_time_slots(restaurant_id, meal_type, booking_date):
    """Get available time slots for a restaurant and meal type"""
    conn = get_connection()
    with conn.cursor() as cur:
        # For restaurants, we'll use a simple approach with default time slots
        # In a real system, you might have a separate restaurant_time_slots table
        # For now, we'll generate standard time slots based on meal type
        if meal_type == 'lunch':
            default_slots = [
                {'start_time': '11:30:00', 'end_time': '12:30:00', 'available_capacity': 20},
                {'start_time': '12:30:00', 'end_time': '13:30:00', 'available_capacity': 20},
                {'start_time': '13:30:00', 'end_time': '14:30:00', 'available_capacity': 20},
            ]
        else:  # dinner
            default_slots = [
                {'start_time': '18:30:00', 'end_time': '19:30:00', 'available_capacity': 20},
                {'start_time': '19:30:00', 'end_time': '20:30:00', 'available_capacity': 20},
                {'start_time': '20:30:00', 'end_time': '21:30:00', 'available_capacity': 20},
                {'start_time': '21:30:00', 'end_time': '22:30:00', 'available_capacity': 20},
            ]
        
        # Check if there are any existing bookings for this restaurant on the given date
        cur.execute("""
            SELECT booking_time, number_of_guests 
            FROM meal_bookings 
            WHERE restaurant_id = %s AND meal_type = %s AND booking_date = %s AND status = 'confirmed'
        """, [restaurant_id, meal_type, booking_date])
        bookings = cur.fetchall()
        
        # Adjust available capacity based on existing bookings
        booked_slots = {}
        for booking in bookings:
            booking_time = booking['booking_time']
            guests = booking['number_of_guests']
            if booking_time in booked_slots:
                booked_slots[booking_time] += guests
            else:
                booked_slots[booking_time] = guests
        
        # Update available capacity for each slot
        for slot in default_slots:
            slot_time = slot['start_time']
            if slot_time in booked_slots:
                slot['available_capacity'] = max(0, slot['available_capacity'] - booked_slots[slot_time])
        
        # Filter out slots with no available capacity
        available_slots = [slot for slot in default_slots if slot['available_capacity'] > 0]
        
    conn.close()
    return available_slots

def update_meal_booking_status(booking_id, status):
    """Update meal booking status"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("UPDATE meal_bookings SET status = %s WHERE id = %s", [status, booking_id])
        conn.commit()
    conn.close()

def get_meal_booking_details(booking_id):
    """Get detailed meal booking information"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT mb.*, h.hotel_name, h.address as hotel_location, h.level as hotel_level,
                   h.lunch_price, h.dinner_price, h.meal_amenities,
                   u.name as user_name, u.email as user_email,
                   t.title as trip_title, t.end_location as trip_destination
            FROM meal_bookings mb
            JOIN hotels h ON mb.hotel_id = h.id
            JOIN users u ON mb.user_id = u.id
            JOIN trips t ON mb.trip_id = t.id
            WHERE mb.id = %s
        """, [booking_id])
        booking = cur.fetchone()
    conn.close()
    return booking

def get_meal_booking_stats():
    """Get meal booking statistics for admin dashboard"""
    conn = get_connection()
    with conn.cursor() as cur:
        # Total meal bookings
        cur.execute("SELECT COUNT(*) as total FROM meal_bookings")
        total = cur.fetchone()['total']
        
        # By status
        cur.execute("""
            SELECT status, COUNT(*) as count 
            FROM meal_bookings 
            GROUP BY status
        """)
        status_counts = cur.fetchall()
        
        # By meal type
        cur.execute("""
            SELECT meal_type, COUNT(*) as count 
            FROM meal_bookings 
            GROUP BY meal_type
        """)
        meal_type_counts = cur.fetchall()
        
        # By hotel level
        cur.execute("""
            SELECT h.level, COUNT(*) as count 
            FROM meal_bookings mb
            JOIN hotels h ON mb.hotel_id = h.id
            GROUP BY h.level
        """)
        level_counts = cur.fetchall()
        
        # Total revenue
        cur.execute("SELECT SUM(total_price) as total FROM meal_bookings WHERE status = 'confirmed'")
        revenue = cur.fetchone()
        total_revenue = revenue['total'] if revenue['total'] else 0
        
    conn.close()
    return {
        'total_bookings': total,
        'status_counts': status_counts,
        'meal_type_counts': meal_type_counts,
        'level_counts': level_counts,
        'total_revenue': float(total_revenue)
    }

def get_monthly_expenses_user(uid):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT DATE_FORMAT(e.expense_date,'%%b %%Y') as month,DATE_FORMAT(e.expense_date,'%%Y-%%m') as mkey,SUM(e.amount) as total FROM expenses e JOIN trips t ON e.trip_id=t.id WHERE t.user_id=%s AND e.budget_status='approved' GROUP BY mkey ORDER BY mkey DESC LIMIT 6",[uid])
        r=c.fetchall()
    conn.close(); return list(reversed(r))

def get_monthly_expenses_admin():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT DATE_FORMAT(expense_date,'%%b %%Y') as month,DATE_FORMAT(expense_date,'%%Y-%%m') as mkey,SUM(amount) as total FROM expenses WHERE budget_status='approved' GROUP BY mkey ORDER BY mkey DESC LIMIT 12")
        r=c.fetchall()
    conn.close(); return list(reversed(r))

def get_category_totals_admin():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT category,SUM(amount) as total FROM expenses WHERE budget_status='approved' GROUP BY category")
        r=c.fetchall()
    conn.close(); return r

def get_user_categories(uid):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT DISTINCT e.category FROM expenses e JOIN trips t ON e.trip_id=t.id WHERE t.user_id=%s AND e.budget_status='approved'",[uid])
        r=[row['category'] for row in c.fetchall()]
    conn.close(); return r

# ══ SETTLEMENT ════════════════════════════════════════════════
def calculate_settlement(trip_id):
    trip = get_trip_by_id(trip_id)
    participants = get_participants(trip_id)
    expenses = get_expenses_by_trip(trip_id)
    total_expense = sum(float(e['amount']) for e in expenses if e['budget_status']=='approved')
    n = len(participants) if participants else 1
    per_person = round(total_expense / n, 2) if n > 0 else 0
    settlements = []
    for p in participants:
        paid = float(p['contribution'])
        owe = round(per_person - paid, 2)
        settlements.append({'name': p['name'], 'email': p['email'],
                            'paid': paid, 'share': per_person, 'owe': owe})
    return {'total': total_expense, 'per_person': per_person,
            'participants': n, 'settlements': settlements,
            'budget': float(trip['total_budget']),
            'remaining': float(trip['total_budget']) - total_expense}

# ══ NOTIFICATIONS ═════════════════════════════════════════════
def add_notification(trip_id, user_id, message, notif_type='general'):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("INSERT INTO notifications(trip_id,user_id,message,notif_type) VALUES(%s,%s,%s,%s)",
                  (trip_id,user_id,message,notif_type))
    conn.commit(); conn.close()

def get_notifications(user_id):
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT n.*,t.title as trip_title FROM notifications n JOIN trips t ON n.trip_id=t.id WHERE n.user_id=%s ORDER BY n.created_at DESC LIMIT 20",[user_id])
        r=c.fetchall()
    conn.close(); return r

def mark_notification_read(nid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("UPDATE notifications SET is_read=1 WHERE id=%s",[nid])
    conn.commit(); conn.close()

def mark_all_read(user_id):
    conn=get_connection()
    with conn.cursor() as c: c.execute("UPDATE notifications SET is_read=1 WHERE user_id=%s",[user_id])
    conn.commit(); conn.close()

def count_unread(user_id):
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM notifications WHERE user_id=%s AND is_read=0",[user_id]); r=c.fetchone()
    conn.close(); return r['cnt']

def send_settlement_notifications(trip_id):
    trip = get_trip_by_id(trip_id)
    s = calculate_settlement(trip_id)
    uid = trip['user_id']
    msg = (f"Trip '{trip['title']}' settlement: Total ₹{s['total']:.2f} | "
           f"Per person: ₹{s['per_person']:.2f} | Participants: {s['participants']}")
    add_notification(trip_id, uid, msg, 'settlement')
    if s['total'] > float(trip['total_budget']) * 0.9:
        add_notification(trip_id, uid,
            f"⚠️ Budget Alert: Trip '{trip['title']}' has used {(s['total']/float(trip['total_budget'])*100):.1f}% of budget!",
            'budget_alert')

# ══ CONTACT & FEEDBACK ════════════════════════════════════════
def add_contact(name, email, subject, message):
    conn=get_connection()
    with conn.cursor() as c: c.execute("INSERT INTO contact_messages(name,email,subject,message) VALUES(%s,%s,%s,%s)",(name,email,subject,message))
    conn.commit(); conn.close()

def get_all_contacts():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT * FROM contact_messages ORDER BY created_at DESC"); r=c.fetchall()
    conn.close(); return r

def delete_contact(cid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM contact_messages WHERE id=%s",[cid])
    conn.commit(); conn.close()

def count_contacts():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM contact_messages"); r=c.fetchone()
    conn.close(); return r['cnt']

def add_feedback(user_id, rating, text):
    conn=get_connection()
    with conn.cursor() as c: c.execute("INSERT INTO feedback(user_id,rating,feedback_text) VALUES(%s,%s,%s)",(user_id,rating,text))
    conn.commit(); conn.close()

def get_all_feedback():
    conn=get_connection()
    with conn.cursor() as c:
        c.execute("SELECT f.*,u.name as user_name FROM feedback f JOIN users u ON f.user_id=u.id ORDER BY f.created_at DESC")
        r=c.fetchall()
    conn.close(); return r

def delete_feedback(fid):
    conn=get_connection()
    with conn.cursor() as c: c.execute("DELETE FROM feedback WHERE id=%s",[fid])
    conn.commit(); conn.close()

def count_feedback():
    conn=get_connection()
    with conn.cursor() as c: c.execute("SELECT COUNT(*) as cnt FROM feedback"); r=c.fetchone()
    conn.close(); return r['cnt']

# ══ SMART PLACE SUGGESTIONS ═══════════════════════════════════
PLACE_DATA = {
    'mumbai': {'spots':['Gateway of India','Marine Drive','Elephanta Caves','Juhu Beach','Siddhivinayak Temple'],'cost':3000},
    'delhi': {'spots':['Red Fort','Qutub Minar','India Gate','Humayun Tomb','Lotus Temple'],'cost':2500},
    'goa': {'spots':['Calangute Beach','Basilica of Bom Jesus','Dudhsagar Falls','Fort Aguada','Anjuna Flea Market'],'cost':2000},
    'jaipur': {'spots':['Amber Fort','City Palace','Hawa Mahal','Jantar Mantar','Nahargarh Fort'],'cost':2200},
    'agra': {'spots':['Taj Mahal','Agra Fort','Fatehpur Sikri','Mehtab Bagh','Itmad-ud-Daulah'],'cost':2800},
    'manali': {'spots':['Rohtang Pass','Solang Valley','Hadimba Temple','Old Manali','Beas River'],'cost':3500},
    'lonavala': {'spots':['Bhushi Dam','Tiger Point','Karla Caves','Lohagad Fort','Rajmachi Fort'],'cost':1500},
    'shimla': {'spots':['The Mall Road','Christ Church','Jakhu Temple','Kufri','Chadwick Falls'],'cost':2800},
    'rishikesh': {'spots':['Laxman Jhula','Ram Jhula','Triveni Ghat','Rajaji National Park','Beatles Ashram'],'cost':1800},
    'udaipur': {'spots':['City Palace','Lake Pichola','Jag Mandir','Saheliyon Ki Bari','Fateh Sagar Lake'],'cost':2400},
}

def suggest_visit_places(start, end):
    suggestions = []
    for key, data in PLACE_DATA.items():
        if key in start.lower() or key in end.lower() or key in (start+end).lower():
            suggestions.append({'place': key.title(), 'spots': data['spots'], 'cost': data['cost']})
    if not suggestions:
        suggestions = [
            {'place': start, 'spots': ['Local Market','Main Temple','Heritage Site','City Center','Viewpoint'], 'cost': 2000},
            {'place': end,   'spots': ['Main Attraction','Local Food Street','Museum','Park','Lake/Beach'], 'cost': 2500},
        ]
    return suggestions

def get_all_restaurants():
    """Get all restaurants for admin management"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, restaurant_name, location, city, cuisine_type, 
                   rating, price_range, is_active
            FROM meal_restaurants
            ORDER BY restaurant_name
        """)
        restaurants = cur.fetchall()
    conn.close()
    return restaurants

def get_all_users():
    """Get all users for admin management"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, name, email, role
            FROM users
            ORDER BY name
        """)
        users = cur.fetchall()
    conn.close()
    return users

def get_restaurants_by_location(location):
    """Get restaurants by location/city"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, restaurant_name, cuisine_type, location, city, rating, 
                   price_range, lunch_price, dinner_price, speciality_dishes,
                   facilities, contact_phone, contact_email, opening_hours
            FROM meal_restaurants
            WHERE (city LIKE %s OR location LIKE %s) AND is_active = 1
            ORDER BY rating DESC, restaurant_name
        """, [f'%{location}%', f'%{location}%'])
        restaurants = cur.fetchall()
    conn.close()
    return restaurants

def get_restaurant_details(restaurant_id):
    """Get detailed restaurant information"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, restaurant_name, cuisine_type, location, city, rating, 
                   price_range, lunch_price, dinner_price, speciality_dishes,
                   facilities, contact_phone, contact_email, website,
                   opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                   parking_available, outdoor_seating, delivery_available,
                   takeout_available, reservation_required
            FROM meal_restaurants
            WHERE id = %s AND is_active = 1
        """, [restaurant_id])
        restaurant = cur.fetchone()
    conn.close()
    return restaurant

def get_all_meal_restaurants():
    """Get all meal restaurants for admin management"""
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, restaurant_name, cuisine_type, location, city, rating, 
                   price_range, lunch_price, dinner_price, speciality_dishes,
                   facilities, contact_phone, contact_email, opening_hours,
                   is_active
            FROM meal_restaurants
            ORDER BY restaurant_name
        """)
        restaurants = cur.fetchall()
    conn.close()
    return restaurants

def add_meal_restaurant(restaurant_name, cuisine_type, location, city, rating, 
                       price_range, lunch_price, dinner_price, speciality_dishes,
                       facilities, contact_phone, contact_email, website,
                       opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                       parking_available, outdoor_seating, delivery_available,
                       takeout_available, reservation_required):
    """Add a new meal restaurant"""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO meal_restaurants (
                    restaurant_name, cuisine_type, location, city, rating,
                    price_range, lunch_price, dinner_price, speciality_dishes,
                    facilities, contact_phone, contact_email, website,
                    opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                    parking_available, outdoor_seating, delivery_available,
                    takeout_available, reservation_required, is_active
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 1)
            """, [restaurant_name, cuisine_type, location, city, rating,
                  price_range, lunch_price, dinner_price, speciality_dishes,
                  facilities, contact_phone, contact_email, website,
                  opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                  parking_available, outdoor_seating, delivery_available,
                  takeout_available, reservation_required])
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Error adding meal restaurant: {e}")
        return False
    finally:
        conn.close()

def update_meal_restaurant(restaurant_id, restaurant_name, cuisine_type, location, city, rating,
                          price_range, lunch_price, dinner_price, speciality_dishes,
                          facilities, contact_phone, contact_email, website,
                          opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                          parking_available, outdoor_seating, delivery_available,
                          takeout_available, reservation_required):
    """Update an existing meal restaurant"""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE meal_restaurants SET
                    restaurant_name = %s, cuisine_type = %s, location = %s, city = %s,
                    rating = %s, price_range = %s, lunch_price = %s, dinner_price = %s,
                    speciality_dishes = %s, facilities = %s, contact_phone = %s,
                    contact_email = %s, website = %s, opening_hours = %s,
                    seating_capacity = %s, lunch_capacity = %s, dinner_capacity = %s,
                    parking_available = %s, outdoor_seating = %s, delivery_available = %s,
                    takeout_available = %s, reservation_required = %s
                WHERE id = %s
            """, [restaurant_name, cuisine_type, location, city, rating,
                  price_range, lunch_price, dinner_price, speciality_dishes,
                  facilities, contact_phone, contact_email, website,
                  opening_hours, seating_capacity, lunch_capacity, dinner_capacity,
                  parking_available, outdoor_seating, delivery_available,
                  takeout_available, reservation_required, restaurant_id])
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Error updating meal restaurant: {e}")
        return False
    finally:
        conn.close()

def delete_meal_restaurant(restaurant_id):
    """Delete a meal restaurant (soft delete by setting is_active = 0)"""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE meal_restaurants SET is_active = 0 WHERE id = %s
            """, [restaurant_id])
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Error deleting meal restaurant: {e}")
        return False
    finally:
        conn.close()
