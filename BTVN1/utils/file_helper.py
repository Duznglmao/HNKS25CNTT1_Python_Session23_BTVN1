import os


def create_log_dir(dir_name: str) -> bool:
    """Tạo thư mục lưu trữ log nếu chưa tồn tại. Kiểm tra an toàn để tránh lỗi FileExistsError"""
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
    return True
