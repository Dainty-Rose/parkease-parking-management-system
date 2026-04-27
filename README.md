# ParkEase - Parking and Carservice Management System

## Developer
1. Ahaisibwe Rose - rahaisibwe@student.refactory.academy

## How to Run
1. Install: 'pip install -r requirements.txt'
2. Migrate: 'python manage.py migrate'
3. Create admin: 'python manage.py createsuperuser'
4. Run: 'python manage.py runserver'
5. Visit: http://127.0.0.1:8000/

## Test Accounts for Demo
| Username | Password | Role |

| AdminDR | aba@remi1 | Full access |
| attendant001 - Binta Alex | readyy@1 | Manager Staff |
| user001 - Kamagu Brian| dainty@1 | carService Staff |
| user002 - Aba Asiimwe | asiimwe@1 | parking staff |

## Core Features
1. Vehicle registration with plate validation
2. Fee calculation: Day/Night, Vehicle type, <3 hour rule
3. Receipt generation with Print button
4. Daily revenue reports
5. Role-based access control

## Tech Stack
Django 6.0, SQLite, Bootstrap5