from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class MoviePar(BaseModel):
    title: str
    desc: Optional[str] = None
    duration: Optional[int] = None

class MovieCreate(MoviePar):
    pass

class Movie(MoviePar):
    id: int
    shows: List["Show"] = []

    class Config:
        orm_mode = True

class ScreenPar(BaseModel):
    name: str

class Screen(ScreenPar):
    id:int
    theater_id:int
    seats: List["Seat"] = []

    class Config:
        orm_mode = True

class ScreenCreate(ScreenPar):
    pass

class ShowPar(BaseModel):
    movie_id: int
    screen_id: int
    price: float
    timing: datetime

class ShowCreate(ShowPar):
    pass

class Show(BaseModel):
    id: int
    movie: Movie
    screen: Screen

    class Config:
        orm_mode = True

class Seat(BaseModel):
    id:int
    seat_number:str
    screen_id:int

class TheaterPar(BaseModel):
    name: str

class TheaterCreate(TheaterPar):
    pass

class Theater(TheaterPar):
    id:int
    screens: List[Screen] = []

    class Config:
        orm_mode = True

class BookingCreate(BaseModel):
    user_name: str
    user_email: str
    show_id: int
    seat_ids: List[int]

class Booking(BaseModel):
    id: int
    user_name: str
    user_email: str
    show_id: int
    seat_ids: List[int]
    timing: datetime
    price: float

    class Config:
        orm_mode = True




