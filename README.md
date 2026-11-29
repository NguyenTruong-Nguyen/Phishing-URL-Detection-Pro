# Phát hiện URL lừa đảo (Phishing URL Detection)

Dự án xây dựng hệ thống phát hiện URL lừa đảo bằng Machine Learning, chỉ dựa trên đặc trưng trích xuất từ chuỗi URL, không truy cập website đích.

- **Bài toán:** Binary Classification.
- **Nhãn:** `0 = Legitimate`, `1 = Phishing`.
- **Dataset:** PhiUSIIL Phishing URL Dataset – UCI Machine Learning Repository (ID: 967).
- **Models:** Random Forest, Logistic Regression, K-Nearest Neighbors (KNN).
- **Demo:** Streamlit.
- **Kiến trúc:** Notebook-first, không sử dụng API hoặc backend riêng.

Mã nguồn chính nằm trong thư mục `Phishing-URL-Detection/`. Các lệnh dưới đây được thực hiện từ thư mục gốc (Git root), trừ khi có ghi chú khác.

---

## 1. Demo nhanh (không cần dataset hoặc training)

Repository đã bao gồm model bundle `demo_bundle.joblib`, vì vậy bạn có thể chạy ứng dụng ngay mà không cần tải dataset hoặc huấn luyện model.

### Bước 1: Clone repository

```powershell
git clone https://github.com/NguyenTruong-Nguyen/Phishing-URL-Detection-Pro.git
```

```powershell
cd Phishing-URL-Detection-Pro
```

### Bước 2: Tạo và kích hoạt môi trường ảo

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

### Bước 3: Cài đặt thư viện

```powershell
pip install -r Phishing-URL-Detection\requirements-lock.txt
```

### Bước 4: Chạy ứng dụng

```powershell
streamlit run Phishing-URL-Detection\notebooks\demo_app.py
```

Streamlit sẽ mở ứng dụng trên trình duyệt. Bạn có thể nhập URL để kiểm tra hoặc sử dụng chức năng dự đoán từ file CSV nếu được hỗ trợ trong giao diện.

**Lưu ý:** Model bundle được tạo bằng scikit-learn 1.9.1. Nên sử dụng đúng phiên bản trong `requirements-lock.txt` để tránh lỗi tương thích khi tải model.

---

## 2. Dataset

Dự án sử dụng **PhiUSIIL Phishing URL Dataset** từ UCI Machine Learning Repository.

- Dataset: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset
- File cần sử dụng: `PhiUSIIL_Phishing_URL_Dataset.csv`.

Sau khi tải, đặt file vào:

```text
Phishing-URL-Detection/
└── data/
    └── raw/
        └── PhiUSIIL_Phishing_URL_Dataset.csv
```

Dataset gốc không được commit lên GitHub để tránh làm repository nặng.

---

## 3. Tái lập quy trình nghiên cứu

Phần này dành cho người muốn chạy lại quá trình tiền xử lý dữ liệu, huấn luyện, đánh giá và so sánh các mô hình.

### Bước 1: Cài đặt môi trường nghiên cứu

Từ Git root:

```powershell
pip install -r Phishing-URL-Detection\requirements.txt
```

Cài thêm kernel cho Jupyter Notebook nếu cần:

```powershell
pip install ipykernel
```

### Bước 2: Kiểm thử

```powershell
cd Phishing-URL-Detection
```

```powershell
python -m pytest
```

### Bước 3: Export partitions

Sau khi đặt dataset vào đúng thư mục, chạy:

```powershell
python -m src.train.export_partitions
```

### Bước 4: Chạy notebooks

Mở thư mục `notebooks/` và thực hiện lần lượt:

1. `00_eda.ipynb` – Exploratory Data Analysis.
2. `01_feature_engineering.ipynb` – Feature Engineering.
3. `02_random_forest.ipynb` – Random Forest.
4. `03_logistic_regression.ipynb` – Logistic Regression.
5. `04_knn.ipynb` – K-Nearest Neighbors.
6. `05_model_evaluation.ipynb` – Model Evaluation và lựa chọn mô hình.

Chọn kernel `.venv` khi chạy notebook.

Notebook 05 thực hiện đánh giá tổng hợp và export model bundle.

---

## 4. Nguyên tắc thực nghiệm

- **Configuration A (24 features)** là cấu hình chính thức.
- Configuration B chỉ phục vụ phân tích và so sánh.
- Lựa chọn model trên Validation theo thứ tự: F1-score của lớp Phishing → Recall khi chênh lệch F1 không quá 0.001 → thời gian dự đoán.
- Final Test chỉ được sử dụng tại cell cuối của notebook 05 và chạy một lần.
- Feature extractor thống nhất được triển khai tại `src/feature_extraction.py`.
- Không sử dụng thông tin từ Final Test để lựa chọn hoặc điều chỉnh mô hình.

---

## 5. Cấu trúc dự án

```text
Phishing-URL-Detection-Pro/
│
├── README.md
├── .gitignore
│
└── Phishing-URL-Detection/
    ├── data/
    │   ├── demo/
    │   │   └── demo_urls.csv
    │   ├── raw/
    │   └── partitions/
    │
    ├── models/
    │   └── demo_bundle.joblib
    │
    ├── notebooks/
    │   ├── 00_eda.ipynb
    │   ├── 01_feature_engineering.ipynb
    │   ├── 02_random_forest.ipynb
    │   ├── 03_logistic_regression.ipynb
    │   ├── 04_knn.ipynb
    │   ├── 05_model_evaluation.ipynb
    │   └── demo_app.py
    │
    ├── src/
    │   ├── feature_extraction.py
    │   ├── preprocessing.py
    │   ├── modeling.py
    │   ├── evaluation.py
    │   └── train/
    │
    ├── tests/
    ├── reports/
    ├── requirements.txt
    └── requirements-lock.txt
```

---

## 6. Quản lý dữ liệu và model

Các quy tắc lưu trữ trong repository:

| Thành phần | Trạng thái |
|---|---|
| Source code | Commit |
| Notebooks | Commit |
| Tests | Commit |
| Reports | Commit |
| Demo dataset | Commit |
| Demo model bundle | Commit |
| Raw dataset | Không commit |
| Generated partitions | Không commit |
| Virtual environment | Không commit |
| Cache và file tạm | Không commit |

Model bundle được commit nhằm giúp người dùng chạy demo ngay mà không cần thực hiện lại quá trình training.

---

## 7. Công nghệ sử dụng

- Python
- Pandas, NumPy
- Scikit-learn
- Joblib
- Streamlit
- Matplotlib, Seaborn
- Pytest
- Jupyter Notebook

---

**Project:** Phishing URL Detection Pro  
**Purpose:** Machine Learning project for phishing URL classification.
