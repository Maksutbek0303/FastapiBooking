from booking_app.database.models import (Country, UserProfile, City,
                                         Service, Hotel,HotelImage, Room, Review,
                                         Booking)
from sqladmin import ModelView

class CountryAdmin(ModelView, model=Country):
    column_list = [Country.id, Country.country_name]


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name]


class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id, Service.service_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name]


class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.id, HotelImage.hotel_id]


class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_hotel, Room.room_name]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.review_hotel, Review.review_user]


class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.id, Booking.booking_hotel]


