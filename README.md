# Smart Trip Expenses & Budget Management System
**Final Year Major Web Application Project — MCA**

---

## 🚀 Quick Setup (3 Steps)

### Step 1 — Start XAMPP
Open XAMPP → Start **Apache** and **MySQL**

### Step 2 — Install & Initialize
```bash
cd Smart_Trip_Expenses_Tracker
python -m pip install PyMySQL==1.1.0 Flask==3.0.0 Werkzeug==3.0.1
python setup_admin.py
```
This auto-creates the database `smart_trip_db`, all tables, 26 sample hotels, and the admin account.

### Step 3 — Run
```bash
python app.py
```
Open → **http://localhost:3000**

---

## 🔐 Default Login Credentials

| Role  | Email                        | Password  |
|-------|------------------------------|-----------|
| Admin | admin@tripmanager.com        | admin123  |
| User  | Register at /user/register   | (your choice) |

---

## ✨ Core Features

### 🛡️ Budget Protection Engine
- User sets total budget when creating a trip
- Every expense is validated: `amount <= remaining_budget`
- Expenses exceeding budget → **automatically REJECTED**
- Dashboard shows real-time remaining budget with color-coded progress bars

### 🧮 Auto Expense Calculation
- Remaining Budget = `total_budget − SUM(approved expenses)`
- Budget Utilization % = `(total_spent / total_budget) × 100`
- Progress bar turns: 🟢 Green (<70%) → 🟡 Yellow (70–90%) → 🔴 Red (>90%)

### 👥 Participant Expense Sharing
- Add participants (name, email, phone) to any trip
- After trip completion: Per Person Share = `Total Expense ÷ No. of Participants`
- Settlement report shows who owes what
- Settlement notifications auto-sent on trip completion

### 🏨 Smart Hotel Recommendation
- Search hotels by destination place name
- Filter by **max price per night** matching remaining budget
- 26 pre-loaded hotels across 10+ cities
- Hotel booking cost validated against budget → rejected if exceeds
- Booking auto-adds as expense in 'Accommodation' category

### 🗺️ Visit Place Suggestions
- Enter start + destination → system suggests tourist spots
- Covers: Mumbai, Delhi, Goa, Jaipur, Agra, Manali, Lonavala, Shimla, Rishikesh, Udaipur
- Custom places can be added with tourist spots and estimated cost

### 🔔 Notification System
- Settlement notification sent on trip completion
- Budget alert if spending > 90% of budget
- Unread count shown in sidebar badge

---

## 📁 Project Structure

```
Smart_Trip_Expenses_Tracker/
├── app.py                    ← Main Flask app (entry point)
├── config.py                 ← DB & secret key config
├── models.py                 ← All DB queries (MVC Model layer)
├── setup_admin.py            ← One-time DB setup script
├── requirements.txt
│
├── admin/
│   ├── __init__.py           ← Admin Blueprint registration
│   └── routes.py             ← Admin routes (protected)
│
├── user/
│   ├── __init__.py           ← User Blueprint registration
│   └── routes.py             ← User routes (protected)
│
├── templates/
│   ├── home.html             ← Public landing page
│   ├── about.html            ← About page
│   ├── contact.html          ← Contact form
│   ├── 404.html              ← Error page
│   ├── layout/
│   │   ├── admin_base.html   ← Admin sidebar layout
│   │   └── user_base.html    ← User sidebar layout
│   ├── admin/                ← 12 admin templates
│   └── user/                 ← 15 user templates
│
├── static/
│   ├── css/style.css         ← Complete stylesheet
│   └── js/main.js            ← Interactive JS
│
└── database/
    └── schema.sql            ← Full MySQL schema + sample data
```

---

## 🗄️ Database Tables

| Table | Purpose |
|-------|---------|
| `users` | Authentication, roles (admin/user) |
| `trips` | Trip details with budget tracking |
| `participants` | Trip members for expense sharing |
| `visit_places` | Tourist spots per trip |
| `hotels` | Hotel database with pricing |
| `bookings` | Hotel reservations |
| `expenses` | Budget-validated expense records |
| `notifications` | Settlement & budget alerts |
| `contact_messages` | Public contact form submissions |
| `feedback` | Star ratings & user feedback |

---

## 🌐 URL Routes

### Public
| Route | Description |
|-------|-------------|
| `/` | Landing page |
| `/about` | About page |
| `/contact` | Contact form |
| `/user/login` | User login |
| `/user/register` | User registration |
| `/admin/login` | Admin login |

### User Panel (`/user/`)
| Route | Description |
|-------|-------------|
| `/user/dashboard` | Overview + charts |
| `/user/trips` | All trips |
| `/user/trips/add` | Create trip |
| `/user/trips/<id>` | Trip detail (participants, places, expenses, bookings) |
| `/user/expenses` | All expenses with filter |
| `/user/expenses/add` | Add expense (budget validated) |
| `/user/hotels` | Search & filter hotels |
| `/user/hotels/book/<id>` | Book a hotel |
| `/user/trips/<id>/settlement` | View & send settlement |
| `/user/notifications` | View alerts |
| `/user/reports` | Charts & budget analysis |
| `/user/feedback` | Submit star rating |
| `/user/profile` | Change password |

### Admin Panel (`/admin/`)
| Route | Description |
|-------|-------------|
| `/admin/dashboard` | System stats + analytics |
| `/admin/users` | Manage users |
| `/admin/trips` | Monitor all trips |
| `/admin/expenses` | Monitor all expenses + rejections |
| `/admin/bookings` | All hotel bookings |
| `/admin/hotels` | CRUD hotel database |
| `/admin/locations` | View all visit places |
| `/admin/contact_messages` | View/delete messages |
| `/admin/feedback` | View/delete feedback |

---

## ⚙️ Tech Stack

- **Backend:** Python 3.8+, Flask 3.0, Flask Blueprints
- **Database:** MySQL 8.0 via PyMySQL 1.1.0
- **Frontend:** Bootstrap 5.3, Chart.js, FontAwesome 6.4
- **Auth:** Flask Session + Werkzeug PBKDF2 password hashing
- **Architecture:** MVC Pattern, Blueprint-based modular design
- **Server:** Development — `python app.py` (port 3000)
