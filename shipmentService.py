from sqlalchemy.orm import Session

from models import ShipmentModel
from schema import ShipmentUpdate
from exceptions import AppException


# Cập nhật thông tin đơn giao hàng theo shipment_id
def update_shipment_service(db: Session, shipment_id: int, shipment_update: ShipmentUpdate):
    # Tìm đơn giao hàng trong database theo id
    shipment = db.query(ShipmentModel).filter(
        ShipmentModel.id == shipment_id
    ).first()

    # Nếu không tìm thấy, trả về lỗi 404 Not Found
    if shipment is None:
        raise AppException(status_code=404, message="Không tìm thấy đơn giao hàng")

    # Cập nhật dữ liệu mới vào bản ghi cũ
    shipment.receiver_name = shipment_update.receiver_name
    shipment.delivery_address = shipment_update.delivery_address

    # Lưu thay đổi thật vào MySQL
    db.commit()

    # Lấy lại dữ liệu mới nhất từ database sau khi commit
    db.refresh(shipment)

    return shipment
