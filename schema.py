from pydantic import BaseModel


# Schema dữ liệu client gửi lên để cập nhật đơn giao hàng
class ShipmentUpdate(BaseModel):
    receiver_name: str
    delivery_address: str


# Schema dữ liệu trả về cho client sau khi cập nhật thành công
class ShipmentResponse(BaseModel):
    id: int
    tracking_code: str
    receiver_name: str
    delivery_address: str

    class Config:
        from_attributes = True
