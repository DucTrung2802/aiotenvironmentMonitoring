import time
from scripts.fetch_data import fetch_dht11_data, save_data
from scripts.firebase_update import update_dht11_predict, update_gas_data
from models.predict_rain import predict_rain_probability_from_file
from scripts.mq2_monitor import check_gas_and_control_led, cleanup

if __name__ == '__main__':
    print("Bắt đầu thu thập dữ liệu từ cảm biến DHT11 và MQ2... (Nhấn Ctrl+C để dừng)")
    try:
        while True:
            # Kiểm tra khí gas và điều khiển LED
            gas_detected = check_gas_and_control_led()
            print(f"Phát hiện khí gas: {'CÓ' if gas_detected else 'KHÔNG'}")
            
            # Cập nhật dữ liệu khí gas lên Firebase
            if gas_detected:
                update_gas_data(gas_detected)


            # Lấy dữ liệu từ cảm biến DHT11
            data = fetch_dht11_data()
            if data:
                print(f"[{data['timestamp']}] - Nhiệt độ: {data['temperature']}°C, Độ ẩm: {data['humidity']}%")
                save_data(data)

                # Dự đoán mưa
                try:
                    probability = predict_rain_probability_from_file()
                    print(f"Xác suất có mưa: {probability * 100:.2f}%")
                    data['rain_probability'] = round(probability * 100, 2)
                except Exception as e:
                    print(f"Không thể dự đoán mưa: {e}")
                    data['rain_probability'] = None
                
                # Cập nhật dữ liệu DHT11 và dự đoán lên Firebase
                update_dht11_predict(data)

            time.sleep(5)
    except KeyboardInterrupt:
        print("\nĐã dừng chương trình.")
        cleanup()
