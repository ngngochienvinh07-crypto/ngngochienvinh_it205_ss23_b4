def calculate_average(scores):
    """
    Tính điểm trung bình của sinh viên, bỏ qua bẫy dữ liệu không phải số
    và bẫy danh sách điểm rỗng.
    """
    if not scores:
        return 0.0
        
    valid_scores = []
    for score in scores:
        # Bẫy dữ liệu điểm không hợp lệ (chỉ nhận int hoặc float)
        if isinstance(score, (int, float)):
            valid_scores.append(score)
            
    if not valid_scores:
        return 0.0
        
    return sum(valid_scores) / len(valid_scores)