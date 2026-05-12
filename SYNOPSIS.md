# PROJECT SYNOPSIS

## Smart Trip Expenses & Budget Management System

---

**Institute:** KIT's Institute of Management Education and Research (Autonomous), Kolhapur
**Department:** Master of Computer Applications (MCA)
**Academic Year:** 2024–2025
**Project Type:** Final Year Major Web Application Project

---

## 1. Introduction

The Smart Trip Expenses & Budget Management System is a web-based application developed using Python Flask following the MVC (Model-View-Controller) architectural pattern. It addresses the real-world problem of uncontrolled travel spending by providing an intelligent, budget-aware expense tracking platform.

The system enforces strict budget discipline — any expense entered that would exceed the remaining trip budget is automatically rejected before being stored. This "Budget Protection Engine" is the core differentiator of the system.

---

## 2. Problem Statement

Travelers frequently overspend during trips due to:
- Lack of real-time budget visibility
- No automated enforcement of spending limits
- Manual and error-prone expense splitting among group members
- No centralized platform combining trip planning, hotel search, and expense tracking

---

## 3. Objectives

1. Develop a centralized web platform for complete trip lifecycle management
2. Implement a budget validation middleware that auto-rejects over-budget expenses
3. Automate per-person expense calculation for group travel participants
4. Integrate smart hotel recommendations filtered by remaining budget
5. Generate visual analytics reports for expense tracking
6. Provide a role-based system with separate Admin and User panels
7. Send automated settlement notifications upon trip completion

---

## 4. Proposed System

The proposed system provides two role-based panels:

**User Panel** allows travelers to:
- Create trips with defined budgets
- Add participants for expense sharing
- Add tourist visit places along the route
- Search and book hotels matching remaining budget
- Log expenses (auto-rejected if over budget)
- View settlement reports and per-person shares
- Receive notifications after trip completion

**Admin Panel** allows administrators to:
- Monitor all users, trips, and expenses system-wide
- Manage the hotel database (CRUD)
- View budget violation logs (rejected expenses)
- Manage contact messages and user feedback
- View system-wide analytics with charts

---

## 5. Key Algorithms

### 5.1 Budget Validation Algorithm
```
INPUT: trip_id, expense_amount
1. Fetch trip.total_budget and trip.total_spent from DB
2. remaining = total_budget - total_spent
3. IF expense_amount <= remaining:
     status = 'approved'
     UPDATE trips SET total_spent = total_spent + expense_amount
   ELSE:
     status = 'rejected'
     (expense stored with status='rejected', no deduction made)
4. INSERT expense record with budget_status
OUTPUT: status ('approved' or 'rejected')
```

### 5.2 Equal Expense Splitting Algorithm
```
INPUT: trip_id
1. Fetch all approved expenses for trip → total_expense
2. Fetch all participants → count n
3. per_person = ROUND(total_expense / n, 2)
4. FOR EACH participant p:
     owe = per_person - p.contribution
     IF owe > 0: participant owes money
     IF owe < 0: participant gets refund
     IF owe = 0: settled
5. Return settlement list with owe amounts
OUTPUT: settlement summary per participant
```

### 5.3 Budget Utilization Calculation
```
utilization_pct = (total_spent / total_budget) × 100
IF pct < 70  → GREEN  (Safe)
IF pct < 90  → YELLOW (Warning)  
IF pct >= 90 → RED    (Critical)
```

### 5.4 Smart Hotel Recommendation
```
INPUT: place_name, max_price (optional)
1. SELECT * FROM hotels WHERE place_name LIKE '%input%'
2. IF max_price provided:
     AND price_per_night <= max_price
3. ORDER BY rating DESC
4. Return matching hotels
```

---

## 6. Database Design

The system uses 10 normalized MySQL tables:

| Table | Key Fields |
|-------|-----------|
| users | id, name, email, password, role |
| trips | id, user_id, total_budget, total_spent, status |
| participants | id, trip_id, name, email, contribution |
| visit_places | id, trip_id, place_name, tourist_spots, estimated_cost |
| hotels | id, place_name, hotel_name, price_per_night, rating |
| bookings | id, trip_id, hotel_id, check_in, check_out, total_cost |
| expenses | id, trip_id, amount, category, budget_status |
| notifications | id, trip_id, user_id, message, notif_type, is_read |
| contact_messages | id, name, email, subject, message |
| feedback | id, user_id, rating, feedback_text |

**Relationships:**
- users (1) → (M) trips
- trips (1) → (M) participants
- trips (1) → (M) visit_places
- trips (1) → (M) expenses
- trips (1) → (M) bookings
- hotels (1) → (M) bookings
- users (1) → (M) feedback
- users (1) → (M) notifications

---

## 7. Technology Stack

| Component | Technology |
|-----------|-----------|
| Backend Language | Python 3.8+ |
| Web Framework | Flask 3.0 (Blueprints) |
| Architecture | MVC Pattern |
| Database | MySQL 8.0 |
| DB Driver | PyMySQL 1.1.0 |
| Password Security | Werkzeug PBKDF2-SHA256 |
| Authentication | Flask Session |
| Frontend CSS | Bootstrap 5.3 |
| Charts | Chart.js |
| Icons | FontAwesome 6.4 |
| Fonts | Google Fonts (Nunito) |

---

## 8. System Modules

1. **Authentication Module** — Register, Login, Logout, Session management
2. **Trip Management Module** — CRUD trips with budget settings
3. **Budget Engine Module** — Validation, tracking, utilization calculation
4. **Expense Management Module** — Budget-aware expense logging
5. **Participant Module** — Add members, track contributions
6. **Visit Places Module** — Route planning, tourist spot suggestions
7. **Hotel Module** — Budget-filtered recommendations and booking
8. **Settlement Module** — Equal splitting, settlement report generation
9. **Notification Module** — Auto-alerts on completion and budget warnings
10. **Reporting Module** — Charts, budget vs expense analysis
11. **Admin Module** — System monitoring, hotel CRUD, user management
12. **Feedback & Contact Module** — User feedback, public contact form

---

## 9. Expected Outcomes

- Travelers will stay within their defined trip budgets due to automated enforcement
- Group expense disputes eliminated through auto-calculated settlement reports
- Trip planning improved through integrated hotel recommendations and place suggestions
- Administrators gain full visibility into system usage and budget violations
- Clean, professional MVC codebase suitable for production deployment

---

## 10. Conclusion

The Smart Trip Expenses & Budget Management System demonstrates the integration of multiple technologies into a cohesive, industry-standard web application. The project applies core Computer Science concepts including relational database design, session-based authentication, MVC architecture, and algorithmic budget validation to solve a real-world problem encountered by millions of travelers.

---

**Guide:** Prof. [Guide Name]
**Student:** [Student Name] | Roll No: [XXXX]
