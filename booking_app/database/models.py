from .db import Base
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime


class Country(Base):
    __tablename__ = 'country'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(30), unique=True)
    country_image: Mapped[str] = mapped_column(String)


    user_country: Mapped[List['UserProfile']] = relationship(back_populates='country',
                                                             cascade='all, delete-orphan')
    country_city: Mapped[List['City']] = relationship(back_populates='city_country',
                                                       cascade='all, delete-orphan')
    country_hotel: Mapped[List['Hotel']] = relationship(back_populates='hotel_country',
                                                        cascade='all, delete-orphan')
    def __str__(self):
        return f'{self.country_name}'


class StatusChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'



class UserProfile(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    password: Mapped[str] = mapped_column(String, nullable=False)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)
    user_image: Mapped[str] = mapped_column(String)
    status: Mapped[StatusChoices] = mapped_column(String, Enum(StatusChoices), default=StatusChoices.client)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))

    country: Mapped[Country] = relationship(Country, back_populates='user_country')
    user_review: Mapped[List['Review']] = relationship(back_populates='review_user',
                                                       cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token: Mapped[str] = mapped_column(String)
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class City(Base):
    __tablename__ = 'city'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(30), unique=True)
    city_image: Mapped[str] = mapped_column(String)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))


    city_country: Mapped[Country] = relationship(Country, back_populates='country_city')
    city_hotel: Mapped[List['Hotel']] = relationship(back_populates='hotel_city',
                                                     cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.city_name}'


class Service(Base):
    __tablename__ = 'service'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(56), unique=True)
    service_image: Mapped[str] = mapped_column(String)

    def __str__(self):
        return f'{self.service_name}'

class Hotel(Base):
    __tablename__ = 'hotel'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(100))
    street: Mapped[str] = mapped_column(String(100))
    postal_index: Mapped[int] = mapped_column(Integer, unique=True)
    description: Mapped[str] = mapped_column(Text)
    hotel_video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    hotel_stars: Mapped[int] = mapped_column(Integer)
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))


    hotel_city: Mapped[City] = relationship(City, back_populates='city_hotel')

    hotel_country: Mapped[Country] = relationship(Country, back_populates='country_hotel')

    hotel_image: Mapped[List['HotelImage']] = relationship(back_populates='image_hotel',
                                                           cascade='all, delete-orphan')
    hotel_room: Mapped[List['Room']] = relationship(back_populates='room_hotel',
                                                    cascade='all, delete-orphan')
    hotel_review: Mapped[List['Review']] = relationship(back_populates='review_hotel',
                                                        cascade='all, delete-orphan')
    hotel_booking: Mapped[List['Booking']] = relationship(back_populates='booking_hotel',
                                                          cascade='all, delete-orphan')
    def __str__(self):
        return f'{self.hotel_name}'


class HotelImage(Base):
    __tablename__ = 'hotel_image'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[str] = mapped_column(String)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))


    image_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_image')


class TypeChoices(str, PyEnum):
    SIMPLE = 'SIMPLE'
    LUX = 'LUX'
    VIP = 'VIP'
    PRESIDENT = 'PRESIDENT'


class RStatusChoice(str, PyEnum):
    free = 'свободен'
    booked = 'забронирован'
    busy = 'занят'


class Room(Base):
    __tablename__ = 'room'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    type_choices: Mapped[TypeChoices] = mapped_column(String, Enum(TypeChoices), default=TypeChoices.SIMPLE)
    room_status: Mapped[RStatusChoice] = mapped_column(String,Enum(RStatusChoice), default=RStatusChoice.free)
    room_name: Mapped[str] = mapped_column(String(56))
    room_image: Mapped[str] = mapped_column(String)
    room_number: Mapped[int] = mapped_column(Integer)
    room_for_person: Mapped[int] = mapped_column(Integer)
    #service = models.ManyToManyField(Bonus)
    price: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))


    room_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_room')
    room_booking: Mapped[List['Booking']] = relationship(back_populates='booking_room',
                                                         cascade='all, delete-orphan')
    def __str__(self):
        return f'{self.room_name}'


class Review(Base):
    __tablename__ = 'review'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    stars: Mapped[int] = mapped_column(Integer)
    commit: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    review_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_review')
    review_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_review')

    def __str__(self):
        return f'{self.review_hotel}'

class STATUS_BOOK_CHOICES(str, PyEnum):
    canceled = 'отменено'
    confirmed = 'подтверждено'


class Booking(Base):
    __tablename__ = 'booking'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    total_price: Mapped[int] = mapped_column(Integer)
    status_book: Mapped[STATUS_BOOK_CHOICES] = mapped_column(String, Enum(STATUS_BOOK_CHOICES))

    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))


    booking_hotel : Mapped[Hotel] = relationship(Hotel, back_populates='hotel_booking')
    booking_room: Mapped[Room] = relationship(Room, back_populates='room_booking')

    def __str__(self):
        return f'{self.booking_hotel}'
