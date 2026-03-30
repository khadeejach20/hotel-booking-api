from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, schemas
from database import engine, SessionLocal

# Create tables in MySQL
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hotel Booking API",
    description="A backend system simulating hotel search and booking functionality",
    version="1.0.0"
)


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Seed initial hotel data
@app.on_event("startup")
def seed_data():
    db = SessionLocal()
    if db.query(models.Hotel).count() == 0:
        hotels = [
            models.Hotel(name="Bangkok Palace", city="Bangkok", price_per_night=100),
            models.Hotel(name="Phuket Resort", city="Phuket", price_per_night=200),
            models.Hotel(name="Chiang Mai Retreat", city="Chiang Mai", price_per_night=150),
        ]
        db.add_all(hotels)
        db.commit()
    db.close()


# GET all hotels (with optional city filter)
@app.get("/hotels", response_model=list[schemas.HotelResponse])
def get_hotels(city: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Hotel)
    if city:
        query = query.filter(models.Hotel.city == city)
    return query.all()


# GET hotel by ID
@app.get("/hotels/{hotel_id}", response_model=schemas.HotelResponse)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel


# CREATE booking
@app.post("/bookings", response_model=schemas.BookingResponse)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    if booking.nights <= 0:
        raise HTTPException(status_code=400, detail="Nights must be greater than 0")

    hotel = db.query(models.Hotel).filter(models.Hotel.id == booking.hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")

    new_booking = models.Booking(**booking.dict())
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


# GET all bookings
@app.get("/bookings", response_model=list[schemas.BookingResponse])
def get_bookings(db: Session = Depends(get_db)):
    return db.query(models.Booking).all()