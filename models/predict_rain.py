import joblib
import os
import json
from glob import glob
import pandas as pd

# Đường dẫn mô hình và dữ liệu
MODEL_PATH = os.path.join('models', 'rain_model.pkl')
DATA_DIR = 'data/raw/'

# Tải mô hình
model = joblib.load(MODEL_PATH)

# Hàm đọc file JSON mới nhất từ thư mục data/raw
def get_latest_sensor_data():
    files = sorted(glob(os.path.join(DATA_DIR, 'dht11_*.json')))
    if not files:
        raise FileNotFoundError("Không tìm thấy file dữ liệu cảm biến.")
    latest_file = files[-1]
    with open(latest_file, 'r') as f:
        data = json.load(f)
    return data

# Hàm dự đoán xác suất mưa từ dữ liệu JSON
def predict_rain_probability_from_file() -> float:
    raw_data = get_latest_sensor_data()
    temp = raw_data['temperature']
    humidity = raw_data['humidity']

    # Giả định các đặc trưng bổ sung
    input_data = {
        'temp': temp,
        'dwpt': temp - 1.2,     # Ước lượng điểm sương
        'rhum': humidity,
        'wdir': 270,            # Giả định hướng gió
        'wspd': 5.0,            # Giả định tốc độ gió
        'pres': 1007.0,         # Giả định áp suất
        'coco': 2               # Giả định mây
    }

    # Tạo DataFrame với tên cột để khớp với lúc huấn luyện mô hình
    input_df = pd.DataFrame([input_data])
    prob = model.predict_proba(input_df)[0][1]
    return prob

# Ví dụ sử dụng:
if __name__ == '__main__':
    probability = predict_rain_probability_from_file()
    print(f"Xác suất có mưa: {probability * 100:.2f}%")
