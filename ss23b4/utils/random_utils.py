import random
import string

def generate_assignment_code():
    """
    Sinh ngẫu nhiên mã bài tập định dạng: PY-[4 ký tự chữ hoa hoặc số]
    """
    # Kết hợp chữ cái viết hoa và chữ số từ module chuẩn string
    characters = string.ascii_uppercase + string.digits
    # Lấy ngẫu nhiên 4 ký tự
    random_code = "".join(random.choices(characters, k=4))
    return f"PY-{random_code}"