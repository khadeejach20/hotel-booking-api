from pydantic import BaseModel

class HotelBase(BaseModel):
    name: str
    city: str
    price_per_night: int


class HotelResponse(HotelBase):
    id: int

    class Config:
        orm_mode = True


class BookingCreate(BaseModel):
    hotel_id: int
    user_name: str
    nights: int


class BookingResponse(BookingCreate):
    id: int

    class Config:
        orm_mode = True