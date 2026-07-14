from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=False)
    car_id = Column(Integer, ForeignKey("cars.id"), nullable=False)

    driver = relationship("Driver", back_populates="bookings")
    car = relationship("Car", back_populates="bookings")


class Fleet(Base):
    __tablename__ = "fleets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)

    drivers = relationship("Driver", back_populates="fleet")


class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default="ACTIVE")
    fleet_id = Column(Integer, ForeignKey("fleets.id"), nullable=False)

    fleet = relationship("Fleet", back_populates="drivers")
    bookings = relationship("Booking", back_populates="driver")
    cars = relationship("Car", secondary="bookings", back_populates="drivers")


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20), default="AVAILABLE")

    bookings = relationship("Booking", back_populates="car")
    drivers = relationship("Driver", secondary="bookings", back_populates="cars")