import adafruit_dht
import board
import json
import os
from datetime import datetime

# Cấu hình cảm biến DHT11
SENSOR = adafruit_dht.DHT11(board.D4)

# Đường dẫn lưu trữ dữ liệu
DATA_DIR = 'data/raw/'
os.makedirs(DATA_DIR, exist_ok=True)

# Hàm lấy dữ liệu từ cảm biến DHT11
def fetch_dht11_data():
    try:
        temperature = SENSOR.temperature
        humidity = SENSOR.humidity
        if humidity is not None and temperature is not None:
            return {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'temperature': temperature,
                'humidity': humidity
            }
        else:
            print('Lỗi: Không thể đọc dữ liệu từ cảm biến DHT11')
            return None
    except RuntimeError as error:
        print(f'Lỗi đọc cảm biến: {error.args[0]}')
        return None

# Lưu dữ liệu vào file JSON
def save_data(data):
    if data:
        filename = os.path.join(DATA_DIR, f"dht11_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
        print(f'Dữ liệu đã lưu: {filename}')
    else:
        print('Không có dữ liệu để lưu')
