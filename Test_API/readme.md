# 🚀 API Xử lý File Lớn (Input -> Process -> Output)

Chào mừng các bạn đến với dự án!

Đây là một API server đơn giản sử dụng **FastAPI**, được xây dựng để demo quy trình xử lý file lớn (ví dụ: file text, log, hoặc audio/video) một cách hiệu quả mà **không gây quá tải bộ nhớ (RAM)**.

Dự án này sử dụng kỹ thuật "streaming" (đọc/ghi theo từng đoạn) để xử lý các file mà không cần đọc toàn bộ chúng vào bộ nhớ.

---

##  workflow (Luồng hoạt động chính)

Dự án này hoạt động theo mô hình 3 bước (Upload -> Process -> Download). Toàn bộ "kho" của chúng ta nằm trong 2 thư mục:

* **`input/`**: Nơi chứa "nguyên liệu thô" (file bạn tải lên).
* **`output/`**: Nơi chứa "thành phẩm" (file đã được xử lý).

Đây là luồng làm việc chi tiết:

1.  **Bước 1: Tải lên (Upload)**
    * Bạn (Client) gửi một file text lớn đến API.
    * Server nhận file này và lưu nó vào thư mục `input/`.

2.  **Bước 2: Xử lý (Process)**
    * Bạn gọi một API khác, ra lệnh cho server xử lý file vừa tải lên.
    * Server sẽ:
        * Đọc file từ `input/` (theo từng đoạn).
        * Xử lý từng đoạn đó (ví dụ: đổi thành chữ hoa).
        * Ghi file kết quả vào `output/` (cũng theo từng đoạn).

3.  **Bước 3: Tải về (Download)**
    * Bạn gọi API cuối cùng để tải file thành phẩm.
    * Server sẽ truyền (stream) file từ `output/` về thẳng máy của bạn.



---

## 🔧 Cài đặt và Chạy Server

### Yêu cầu
* Python 3.8+

### Hướng dẫn
1.  **Clone dự án** (hoặc tải về)
    ```bash
    git clone [Link-Repo-Cua-Ban]
    cd [Ten-Thu-Muc-Du-An]
    ```

2.  **(Khuyến khích) Tạo môi trường ảo**
    ```bash
    # Trên Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Trên macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Cài đặt các thư viện cần thiết**
    ```bash
    pip install fastapi "uvicorn[standard]"
    ```
    *(`uvicorn[standard]` sẽ cài `uvicorn` và các thư viện hỗ trợ hiệu suất cao).*

4.  **Chạy Server!**
    ```bash
    uvicorn main:app --reload
    ```
    * `main`: Tên file `main.py` của bạn.
    * `app`: Tên biến `app = FastAPI()` trong file.
    * `--reload`: Server sẽ tự khởi động lại mỗi khi bạn sửa code.

5.  Bây giờ, server của bạn đang chạy tại địa chỉ: `http://127.0.0.1:8000`

---

## 📚 Hướng dẫn sử dụng (API Endpoints)

Đây là 3 API chính để thực hiện workflow.

### 1. `POST /upload-input/`

**Nhiệm vụ:** Tải file "nguyên liệu" của bạn lên kho `input`.

* **Loại request:** `form-data`
* **Dữ liệu gửi lên:** Cần một key tên là `file` đính kèm file của bạn.
* **Kết quả (Thành công):**
    ```json
    {
      "message": "File đã được nạp vào 'input' thành công!",
      "filename": "ten_file_cua_ban.txt"
    }
    ```

### 2. `POST /process/{filename}`

**Nhiệm vụ:** Ra lệnh cho server xử lý một file cụ thể từ kho `input`.

* **Tham số đường dẫn (Path parameter):**
    * `filename`: Tên file bạn muốn xử lý (ví dụ: `ten_file_cua_ban.txt`).
* **Ví dụ gọi (dùng `requests`):**
    `requests.post("http://127.0.0.1:8000/process/ten_file_cua_ban.txt")`
* **Kết quả (Thành công):**
    ```json
    {
      "message": "Đã xử lý file 'ten_file_cua_ban.txt' thành công.",
      "output_file": "output\\ten_file_cua_ban.txt"
    }
    ```

### 3. `GET /download-output/{filename}`

**Nhiệm vụ:** Tải file "thành phẩm" từ kho `output` về máy.

* **Tham số đường dẫn (Path parameter):**
    * `filename`: Tên file kết quả bạn muốn tải về.
* **Ví dụ gọi (dùng trình duyệt):**
    Chỉ cần mở trình duyệt và truy cập: `http://127.0.0.1:8000/download-output/ten_file_cua_ban.txt`
* **Kết quả (Thành công):**
    Trình duyệt sẽ tự động tải file đã xử lý (nội dung đã được viết hoa) về máy của bạn.

---

## 🧪 Cách kiểm thử (Sử dụng file `test_api.py`)

Dự án này có một file `test_api.py` để tự động kiểm tra toàn bộ workflow 3 bước.

1.  **Đảm bảo server đang chạy** (ở một cửa sổ Terminal khác):
    ```bash
    uvicorn main:app --reload
    ```

2.  **Cài đặt thư viện `requests`** (nếu chưa có)
    ```bash
    pip install requests
    ```

3.  **Chạy file test** (ở cửa sổ Terminal mới):
    ```bash
    python test_api.py
    ```

4.  **Xem kết quả:**
    Nếu mọi thứ hoạt động, bạn sẽ thấy thông báo:

    ```
    BẮT ĐẦU TEST QUY TRÌNH (Upload -> Process -> Download)

    --- Bước 1: Test /upload-input/ (sample_data.txt) ---
    Status Code: 200
    ...
    --- Bước 2: Test /process/sample_data.txt ---
    Status Code: 200
    ...
    --- Bước 3: Test /download-output/sample_data.txt ---
    Status Code: 200
    Nội dung tải về:
    HELLO WORLD.
    THIS IS A TEST FILE.
    WE WILL CHECK IF IT BECOMES UPPERCASE.

    KIỂM TRA NỘI DUNG THÀNH CÔNG! (File đã được đổi thành chữ hoa)

    🎉🎉🎉 TEST THÀNH CÔNG! 🎉🎉🎉
    ```