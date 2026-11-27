"""Run GiaoGọn in a local, temporary SQLite preview for visual review only.

This entry point never connects to the persistent application database. Its temporary
SQLite database is deleted when the process exits.
"""
from __future__ import annotations

import os
import tempfile
import uuid
from pathlib import Path

from sqlalchemy import func, select
from werkzeug.security import generate_password_hash

from app import create_app
from models import Order, User


DEMO_ACCOUNTS = [
    ("admin_demo", "DemoAdmin123!", "Admin xem thử", "admin"),
    ("shipper_demo", "DemoShip123!", "Nhân viên xem thử", "staff"),
    ("khach_demo", "DemoClient123!", "Khách hàng xem thử", "customer"),
]


def seed_preview(application):
    Store = application.extensions["store"]
    ids = {username: str(uuid.uuid4()) for username, *_ in DEMO_ACCOUNTS}
    with Store.begin() as session:
        if session.scalar(select(func.count()).select_from(User)):
            raise RuntimeError("Cơ sở dữ liệu xem thử không rỗng; hãy khởi động lại tiến trình xem thử.")
        for username, password, name, role in DEMO_ACCOUNTS:
            session.add(User(
                id=ids[username], username=username, name=name,
                password_hash=generate_password_hash(password), role=role,
            ))
        examples = [
            ("DH-MAU-001", "Nguyễn An", "10.7769", "106.7009", 125000, "assigned", "khach_demo", "shipper_demo"),
            ("DH-MAU-002", "Trần Bình", "10.7821", "106.6946", 0, "pending", "khach_demo", None),
            ("DH-MAU-003", "Lê Chi", "10.7698", "106.7064", 85000, "delivered", "khach_demo", "shipper_demo"),
            ("DH-MAU-004", "Phạm Dũng", "10.7902", "106.7118", 45000, "picked_up", None, "shipper_demo"),
            ("DH-MAU-005", "Võ Hà", "10.7734", "106.7192", 150000, "delivering", None, "shipper_demo"),
        ]
        for code, name, lat, lon, cod, status, owner, shipper in examples:
            session.add(Order(
                id=str(uuid.uuid4()), code=code, name=name,
                phone="0900000000", address="Địa chỉ mẫu, Quận 1, TP. Hồ Chí Minh",
                lat=float(lat), lon=float(lon), note="Đơn dữ liệu xem thử",
                service_minutes=3, cod=cod, cod_collected=(status == "delivered"),
                status=status,
                created_by=ids[owner] if owner else None,
                shipper_id=ids[shipper] if shipper else None,
            ))


def main():
    port = int(os.environ.get("PORT", "5006"))
    with tempfile.TemporaryDirectory(prefix="giaogon-preview-") as temp_dir:
        db_path = Path(temp_dir) / "preview.sqlite"
        app = create_app(f"sqlite:///{db_path.as_posix()}", testing=True)
        app.config["PROPAGATE_EXCEPTIONS"] = False
        try:
            seed_preview(app)
            print("GiaoGon - PREVIEW MODE (temporary SQLite data; main database untouched)")
            print(f"Open http://127.0.0.1:{port}/")
            print("Demo accounts:")
            for username, password, _name, _role in DEMO_ACCOUNTS:
                print(f"  {username} / {password}")
            print("Press Ctrl+C to stop; preview data will be deleted.", flush=True)
            app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False, threaded=True)
        finally:
            app.extensions["engine"].dispose()


if __name__ == "__main__":
    main()





