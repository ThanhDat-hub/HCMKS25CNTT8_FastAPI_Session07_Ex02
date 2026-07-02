# ================== TEST CASE ==================

# Test case 1:
# Input:
# PUT /orders/999/status
# Body:
# {
#     "status": "SHIPPING"
# }
#
# Kết quả hiện tại:
# HTTP 200 OK
# {
#     "statusCode": 200,
#     "message": "Cập nhật thành công",
#     "data": null
# }
#
# Kết quả mong muốn:
# HTTP 404 Not Found
# {
#     "detail": "Order not found"
# }
#
# Lỗi phát hiện:
# - Chỉ dùng print() khi không tìm thấy đơn hàng.
# - Không dừng chương trình bằng HTTPException.
# - API vẫn trả về 200 OK dù đơn hàng không tồn tại.


# Test case 2:
# Input:
# PUT /orders/1/status
# Body:
# {
#     "status": "TRONG_SANG"
# }
#
# Kết quả hiện tại:
# HTTP 200 OK
# {
#     "error": "Trạng thái không hợp lệ"
# }
#
# Kết quả mong muốn:
# HTTP 400 Bad Request
# {
#     "detail": "Trạng thái không hợp lệ"
# }
#
# Lỗi phát hiện:
# - Trả về lỗi bằng return thay vì HTTPException.
# - Trạng thái hợp lệ đang dùng Magic Number (hard-code trực tiếp trong code).
# - Không tuân thủ chuẩn RESTful Status Code.

# Code sau khi sửa
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if data.status not in VALID_STATUS:
        raise HTTPException(
            status_code=400,
            detail="Trạng thái không hợp lệ"
        )

    order["status"] = data.status

    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }