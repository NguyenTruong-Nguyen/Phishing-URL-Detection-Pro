# Phát hiện URL lừa đảo (Phishing URL Detection)

Phân loại URL: **0 = Legitimate, 1 = Phishing**, chỉ dựa trên chuỗi URL (không truy cập website đích).
Dataset PhiUSIIL (UCI id 967). Ba model: Random Forest, Logistic Regression, KNN. Notebook-first + demo Streamlit; không API/backend.

Mã nguồn nằm trong thư mục con `Phishing-URL-Detection/` (source root). Mọi lệnh dưới đây chạy từ **Git root**.

## Cài đặt (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r Phishing-URL-Detection\requirements.txt
```

## Quy trình
1. Đặt `PhiUSIIL_Phishing_URL_Dataset.csv` vào `Phishing-URL-Detection\data\raw\`.
2. Kiểm thử và export partition (một lần duy nhất):
```powershell
cd Phishing-URL-Detection
python -m pytest
python -m src.train.export_partitions
```
3. Chạy lần lượt notebook `00` -> `05` trong `notebooks\` (chọn kernel `.venv`). Notebook 05 tạo `models\demo_bundle.joblib`.
4. Demo (từ Git root):
```powershell
streamlit run Phishing-URL-Detection\notebooks\demo_app.py
```

## Nguyên tắc
- Cấu hình A (24 feature) là chính thức; cấu hình B chỉ để phân tích.
- Chọn model trên Validation: F1 phishing -> (chênh <= 0,001) recall -> thời gian dự đoán.
- Final Test chỉ ở cell cuối notebook 05, chạy một lần.
- Extractor duy nhất: `src/feature_extraction.py`.
- Git chỉ dùng trên máy; dữ liệu, `.joblib` không được commit.
