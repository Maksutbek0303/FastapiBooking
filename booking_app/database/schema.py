from pydantic import BaseModel, EmailStr
from typing import Optional

from sqlalchemy import ForeignKey

from .models import StatusChoices, TypeChoices, RStatusChoice, STATUS_BOOK_CHOICES
from datetime import date, datetime


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str

class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    password: str
    user_image: str
    status: StatusChoices
    date_registered: date
    country_id: int


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    user_image: str
    password: str
    country_id: int


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: int


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    street: str
    postal_index: int
    description: str
    hotel_video: Optional[str]
    hotel_stars: int
    city_id: int
    country_id: int


class HotelInputSchema(BaseModel):
    hotel_name: str
    street: str
    postal_index: int
    description: str
    hotel_video: Optional[str]
    hotel_stars: int


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image: str
    hotel_id: int


class HotelImageInputSchema(BaseModel):
    hotel_image: str
    hotel_id: int



class RoomOutSchema(BaseModel):
    id: int
    type_choices: TypeChoices
    room_status: RStatusChoice
    room_name: str
    room_image: str
    room_number: int
    room_for_person: int
    price: int
    description: str
    hotel_id: int


class RoomInputSchema(BaseModel):
    id: int
    type_choices: TypeChoices
    room_status: RStatusChoice
    room_name: str
    room_image: str
    room_number: int
    room_for_person: int
    price: int
    description: str
    hotel_id: int



class ReviewOutSchema(BaseModel):
    id: int
    stars: int
    commit: str
    created_date: datetime

    user_id: int
    hotel_id: int

class ReviewInputSchema(BaseModel):
    id: int
    stars: int
    commit: str
    created_date: datetime


class BookingOutSchema(BaseModel):
    id: int
    check_in: date
    check_out: date
    total_price: int
    status_book: STATUS_BOOK_CHOICES
    hotel_id: int
    room_id: int


class BookingInputSchema(BaseModel):
    check_in: date
    check_out: date
    total_price: int
    status_book: STATUS_BOOK_CHOICES

