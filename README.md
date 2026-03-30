# Hotel Booking API

A backend system simulating hotel search and booking functionality, built with FastAPI and MySQL.

## Features
- View all hotels
- Filter hotels by city
- View hotel details
- Create bookings
- View all bookings

## Tech Stack
- FastAPI
- MySQL
- SQLAlchemy

## API Preview

![API Docs](screenshot.png)

## How to Run

1. Clone the repo:
git clone https://github.com/khadeejach20/Hotel-Booking-api

cd Hotel-Booking-api


2. Create virtual environment:

python -m venv venv
venv\Scripts\activate


3. Install dependencies:

pip install -r requirements.txt


4. Set up MySQL database:

CREATE DATABASE hotel_db;


5. Update database connection in `database.py`


6. Run server:

uvicorn main:app --reload


7. Open:

http://127.0.0.1:8000/docs


## Author
Khadeeja Chareonsiri