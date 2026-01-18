import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import os

# Đường dẫn tệp dữ liệu và nơi lưu mô hình
DATA_PATH = 'data/datatrainning.csv'
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'rain_model.pkl')

# Tạo thư mục models nếu chưa có
os.makedirs(MODEL_DIR, exist_ok=True)

# Đọc và xử lý dữ liệu
df = pd.read_csv(DATA_PATH)
df = df.drop(columns=['snow', 'wpgt', 'tsun'])
df['rain'] = (df['prcp'] > 0).astype(int)

# Chọn đặc trưng và nhãn
features = ['temp', 'dwpt', 'rhum', 'wdir', 'wspd', 'pres', 'coco']
X = df[features]
y = df['rain']

# Tách dữ liệu huấn luyện và kiểm tra
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Huấn luyện mô hình
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Đánh giá mô hình
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Lưu mô hình
joblib.dump(model, MODEL_PATH)
print(f"\nMô hình đã được lưu tại: {MODEL_PATH}")