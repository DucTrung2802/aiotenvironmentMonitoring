import firebase_admin
from firebase_admin import credentials, db
import json
from datetime import datetime
# Đường dẫn file cấu hình Firebase
CONFIG_PATH = 'config/firebase_config.json'

# Biến toàn cục để lưu trữ ứng dụng Firebase
firebase_app = None

# Khởi tạo kết nối Firebase
def initialize_firebase():
    global firebase_app
    try:
        if not firebase_admin._apps:
            cred = credentials.Certificate(CONFIG_PATH)
            firebase_app = firebase_admin.initialize_app(cred, {
                'databaseURL': 'https://environment-monitoring-d0ddc-default-rtdb.firebaseio.com/'
            })
            print("Kết nối Firebase thành công.")
        else:
            print("Firebase đã được khởi tạo trước đó.")
    except Exception as e:
        print(f"Lỗi kết nối Firebase: {e}")

# Cập nhật dữ liệu lên Firebase
def update_dht11_predict(data):
    try:
        if not firebase_admin._apps:
            initialize_firebase()
        ref = db.reference('/dht11_and_predict')
        ref.set(data)
        print('Dữ liệu đã cập nhật lên Firebase.')
    except Exception as e:
        print(f'Lỗi cập nhật Firebase: {e}')
def update_gas_data(gas_detected):
    try:
        if not firebase_admin._apps:
            initialize_firebase()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ref = db.reference('/mq2')
        ref.push({
                        'timestamp': timestamp,
                        'gas_detected': True
                    })        
        print('Dữ liệu MQ2 đã được cập nhật (update).')
    except Exception as e:
        print(f'Lỗi cập nhật dữ liệu MQ2: {e}')