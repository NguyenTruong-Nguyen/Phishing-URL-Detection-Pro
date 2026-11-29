# Phishing URL Detection
### Machine Learning-Based Phishing URL Classification

## 1. Giới thiệu đề tài (Project Overview)

Phishing là một hình thức tấn công mạng sử dụng các URL hoặc trang web giả mạo nhằm đánh lừa người dùng cung cấp thông tin nhạy cảm như tài khoản, mật khẩu và dữ liệu cá nhân.

Trong bối cảnh các cuộc tấn công phishing ngày càng phổ biến, việc phát hiện sớm những URL độc hại đóng vai trò quan trọng trong việc bảo vệ người dùng trước các mối đe dọa trên Internet.

Đồ án **Phishing URL Detection** tập trung nghiên cứu và xây dựng hệ thống phân loại URL lừa đảo bằng các thuật toán Machine Learning. Hệ thống phân tích các đặc trưng được trích xuất trực tiếp từ chuỗi URL để dự đoán URL thuộc nhóm hợp lệ (Legitimate) hay lừa đảo (Phishing).

Thay vì truy cập website đích hoặc phân tích nội dung trang web, phương pháp được lựa chọn chỉ sử dụng thông tin có trong chuỗi URL. Điều này giúp quá trình phân tích không phụ thuộc vào khả năng truy cập website và hạn chế việc tương tác trực tiếp với các địa chỉ có khả năng độc hại.

## 2. Bài toán nghiên cứu (Problem Statement)

Bài toán được xác định là **Binary Classification**, trong đó mỗi URL được phân loại vào một trong hai nhóm:

| Label | Class | Ý nghĩa |
|---|---|---|
| 0 | Legitimate | URL hợp lệ |
| 1 | Phishing | URL lừa đảo |

Đầu vào của hệ thống là một chuỗi URL. Hệ thống thực hiện trích xuất đặc trưng, chuyển đổi URL thành vector dữ liệu và đưa vector này vào mô hình Machine Learning để dự đoán nhãn.

**Mục tiêu chính:** Xây dựng và đánh giá các mô hình có khả năng phân biệt URL phishing và legitimate dựa trên đặc trưng của chuỗi URL.

## 3. Mục tiêu nghiên cứu (Research Objectives)

Đồ án hướng đến các mục tiêu:

- Nghiên cứu các đặc điểm cấu trúc và thành phần của URL có liên quan đến hành vi phishing.
- Xây dựng quy trình tiền xử lý và trích xuất đặc trưng từ chuỗi URL.
- Huấn luyện và so sánh hiệu quả của nhiều thuật toán Machine Learning.
- Thiết kế quy trình đánh giá nhằm hạn chế rò rỉ dữ liệu (Data Leakage).
- Lựa chọn mô hình phù hợp dựa trên các tiêu chí đánh giá đã xác định.
- Xây dựng ứng dụng demo cho phép người dùng kiểm tra URL bằng mô hình đã huấn luyện.

## 4. Phạm vi nghiên cứu (Research Scope)

### Trong phạm vi

- Phân tích URL dựa trên các đặc trưng cấu trúc và đặc trưng thống kê của chuỗi.
- Sử dụng dữ liệu có nhãn để huấn luyện mô hình Machine Learning.
- So sánh ba thuật toán: Random Forest, Logistic Regression và K-Nearest Neighbors.
- Đánh giá mô hình trên các tập dữ liệu được phân chia theo quy trình thực nghiệm.
- Xây dựng giao diện demo bằng Streamlit.

### Ngoài phạm vi

- Không truy cập hoặc tải nội dung website đích.
- Không phân tích HTML, JavaScript hoặc nội dung trang web.
- Không kiểm tra chứng chỉ SSL, DNS hoặc thông tin đăng ký tên miền theo thời gian thực.
- Không sử dụng Deep Learning hoặc mô hình ngôn ngữ lớn.
- Không xây dựng hệ thống bảo vệ mạng hoặc chặn phishing ở cấp trình duyệt.

Do đó, kết quả dự đoán phản ánh mức độ đáng ngờ dựa trên đặc trưng URL, không phải kết luận tuyệt đối về độ an toàn của website.

## 5. Dataset

Đồ án sử dụng **PhiUSIIL Phishing URL Dataset**, được cung cấp bởi UCI Machine Learning Repository.

- Dataset: PhiUSIIL Phishing URL Dataset.
- Nguồn: UCI Machine Learning Repository.
- Dataset ID: 967.
- Loại bài toán: Binary Classification.
- Nhãn mục tiêu: Legitimate và Phishing.

Nguồn dữ liệu:

https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

Dataset được sử dụng làm cơ sở cho quá trình khám phá dữ liệu, tiền xử lý, xây dựng đặc trưng và huấn luyện các mô hình.

## 6. Phương pháp thực hiện (Methodology)

Quy trình nghiên cứu được tổ chức thành các giai đoạn chính:

1. **Exploratory Data Analysis (EDA):** Khám phá phân phối nhãn, cấu trúc dữ liệu, đặc điểm URL và các yếu tố có thể ảnh hưởng đến quá trình học.
2. **Data Preprocessing:** Kiểm tra dữ liệu, xử lý các vấn đề liên quan đến dữ liệu đầu vào và chuẩn bị dữ liệu cho quá trình huấn luyện.
3. **Feature Engineering:** Trích xuất các đặc trưng từ chuỗi URL để biểu diễn URL dưới dạng vector số.
4. **Model Training:** Huấn luyện và tối ưu các mô hình Machine Learning.
5. **Model Evaluation:** Đánh giá, so sánh mô hình trên các tập dữ liệu tương ứng.
6. **Model Selection:** Lựa chọn mô hình phù hợp dựa trên tiêu chí đánh giá đã xác định.
7. **Deployment Demo:** Tích hợp mô hình đã lựa chọn vào ứng dụng Streamlit.

### Feature Engineering

Hệ thống sử dụng một bộ feature extractor thống nhất được triển khai tại:

`src/feature_extraction.py`

Cấu hình A gồm 24 đặc trưng và được xác định là cấu hình chính thức của nghiên cứu. Cấu hình B được sử dụng cho mục đích phân tích và so sánh bổ sung.

Các đặc trưng được trích xuất từ chính chuỗi URL, không yêu cầu truy cập website đích.

## 7. Các mô hình Machine Learning

Đồ án nghiên cứu và so sánh ba thuật toán:

| Model | Vai trò |
|---|---|
| Random Forest | Mô hình ensemble dựa trên nhiều cây quyết định |
| Logistic Regression | Mô hình phân loại tuyến tính, hỗ trợ phân tích ảnh hưởng của đặc trưng |
| K-Nearest Neighbors (KNN) | Mô hình phân loại dựa trên khoảng cách giữa các điểm dữ liệu |

Việc lựa chọn nhiều thuật toán có đặc điểm khác nhau giúp đánh giá khả năng phân loại URL của các phương pháp Machine Learning dưới cùng một quy trình thực nghiệm.

## 8. Quy trình thực nghiệm và đánh giá

Quy trình đánh giá được thiết kế nhằm đảm bảo việc so sánh mô hình có tính nhất quán và hạn chế Data Leakage.

Các tập dữ liệu được sử dụng theo vai trò riêng biệt:

- **Training Set:** Huấn luyện mô hình.
- **Validation Set:** Đánh giá và lựa chọn mô hình.
- **Final Test Set:** Đánh giá cuối cùng đối với mô hình đã được lựa chọn.

### Tiêu chí đánh giá

Các chỉ số đánh giá tập trung vào khả năng phát hiện URL phishing:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Prediction Time

Trong quá trình lựa chọn mô hình, thứ tự ưu tiên được xác định như sau:

1. F1-score của lớp Phishing.
2. Recall của lớp Phishing nếu chênh lệch F1-score không vượt quá 0.001.
3. Thời gian dự đoán nếu các tiêu chí trước đó tương đương.

Final Test chỉ được sử dụng tại giai đoạn đánh giá cuối cùng, không tham gia vào quá trình lựa chọn hoặc điều chỉnh mô hình.

## 9. Kết quả nghiên cứu (Experimental Results)

Kết quả thực nghiệm được lưu trữ trong thư mục `reports/`, bao gồm:

- Các biểu đồ khám phá dữ liệu.
- Biểu đồ Confusion Matrix.
- Phân tích mức độ quan trọng của đặc trưng.
- Kết quả đánh giá từng mô hình.
- Kết quả so sánh giữa các cấu hình.
- Thông tin mô hình được lựa chọn.

Các kết quả này là cơ sở để phân tích ưu điểm, hạn chế và khả năng ứng dụng của từng thuật toán.

## 10. Ứng dụng minh họa (Demo Application)

Đồ án xây dựng giao diện demo bằng Streamlit để minh họa khả năng ứng dụng của mô hình Machine Learning.

Ứng dụng sử dụng model bundle đã được huấn luyện và lưu tại:

`Phishing-URL-Detection/models/demo_bundle.joblib`

Các chức năng demo được hỗ trợ:

- Nhập URL để thực hiện dự đoán.
- Hiển thị kết quả phân loại.
- Hỗ trợ kiểm tra dữ liệu URL thông qua giao diện ứng dụng.

Demo đóng vai trò minh họa kết quả nghiên cứu, không thay thế các giải pháp bảo mật chuyên dụng.

## 11. Cấu trúc dự án (Project Structure)

```text
Phishing-URL-Detection-Pro/
│
├── README.md
├── .gitignore
│
└── Phishing-URL-Detection/
    ├── data/
    │   ├── demo/
    │   ├── raw/
    │   └── partitions/
    │
    ├── models/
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

## 12. Công nghệ sử dụng (Technologies)

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Model Serialization:** Joblib
- **Data Visualization:** Matplotlib, Seaborn
- **Application Interface:** Streamlit
- **Testing:** Pytest
- **Development Environment:** Jupyter Notebook

## 13. Hạn chế và hướng phát triển (Limitations & Future Work)

### Hạn chế

- Hệ thống chỉ phân tích chuỗi URL, không kiểm tra nội dung website.
- Hiệu quả mô hình phụ thuộc vào chất lượng và tính đại diện của dataset.
- Các URL có cấu trúc mới hoặc khác biệt đáng kể so với dữ liệu huấn luyện có thể làm giảm khả năng dự đoán.
- Hệ thống chưa tích hợp cơ chế cập nhật dữ liệu phishing theo thời gian thực.

### Hướng phát triển

- Mở rộng tập đặc trưng và nghiên cứu thêm các phương pháp biểu diễn URL.
- Đánh giá khả năng tổng quát hóa trên các nguồn dữ liệu độc lập.
- Nghiên cứu kết hợp đặc trưng URL với thông tin tên miền và nội dung website.
- Xây dựng cơ chế cập nhật mô hình khi xuất hiện các hình thức phishing mới.
- Phát triển hệ thống tích hợp vào môi trường sử dụng thực tế.

---

**Project:** Phishing URL Detection  
**Category:** Machine Learning / Cybersecurity  
**Dataset:** PhiUSIIL Phishing URL Dataset (UCI ID 967)
