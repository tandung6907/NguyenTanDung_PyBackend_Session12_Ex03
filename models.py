from sqlalchemy import Column, Integer, String

from database import Base


# Model ánh xạ tới bảng shipments trong MySQL
class ShipmentModel(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True)
    tracking_code = Column(String(50), unique=True, nullable=False)
    receiver_name = Column(String(100), nullable=False)
    delivery_address = Column(String(255), nullable=False)
