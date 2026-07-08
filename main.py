from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from schema import ShipmentUpdate
from response import build_response
from exceptions import AppException, app_exception_handler
import shipmentService

app = FastAPI()

# Đăng ký handler xử lý AppException
app.add_exception_handler(AppException, app_exception_handler)


# API cập nhật thông tin đơn giao hàng
@app.put("/shipments/{shipment_id}")
def update_shipment(
    shipment_id: int,
    shipment_update: ShipmentUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    # Gọi service xử lý logic cập nhật, service tự raise lỗi nếu không tìm thấy
    shipment = shipmentService.update_shipment_service(db, shipment_id, shipment_update)

    # Trả về thông tin đơn giao hàng sau khi cập nhật thành công
    return build_response(
        status_code=200,
        message="Cập nhật đơn giao hàng thành công",
        data={
            "id": shipment.id,
            "tracking_code": shipment.tracking_code,
            "receiver_name": shipment.receiver_name,
            "delivery_address": shipment.delivery_address
        },
        error=None,
        path=str(request.url.path)
    )
