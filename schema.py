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
    shows: List[Show] = []

class ShowPar(BaseModel):
    movie_id: int
    screen_id: int
    price: float
    timing: datetime

class Show(BaseModel):
    id: int
    movie: Movie
    screen: Screen

class ScreenPar(BaseModel):
    name: str

class Screen(Screen):
    id:int
    theater_id:int
    seats: List[Seat] = []

class ScreenCreate(ScreenPar):
    pass

class Seat(BaseModel):
    id:int
    seat_number:str
    screen_id:int

class Theater(BaseModel):
    id:int
    screens: List[Screen] = []

class Booking(BaseModel):
    id:int
    user_name: str
    user_email: str
    booking_date: datetime
    total_price: float


