import os
from fastapi import FastAPI, UploadFile, File, HTTPException
# FileResponse rất hiệu quả để gửi file lớn
from fastapi.responses import FileResponse 

# Khởi tạo ứng dụng
app = FastAPI()

# --- Cấu hình thư mục ---
INPUT_DIR = "input"
OUTPUT_DIR = "output"

# Đảm bảo cả hai thư mục tồn tại
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


# --- Endpoint 1: Tải file (ảnh, video, zip...) VÀO KHO 'input' ---
@app.post("/upload-input/")
async def upload_file_to_input(file: UploadFile = File(...)):
    """
    Nhận một file tải lên (có thể rất lớn) và lưu vào 'input'.
    """
    file_path = os.path.join(INPUT_DIR, file.filename)
    
    try:
        # Ghi file theo từng đoạn (chunk) để tiết kiệm bộ nhớ
        with open(file_path, "wb") as buffer:
            while chunk := await file.read(1024 * 1024): # 1MB chunk
                buffer.write(chunk)
                
        return {
            "message": "File đã được nạp vào 'input' thành công!",
            "filename": file.filename
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        await file.close()


# --- Endpoint 2: Xử lý file từ 'input' -> 'output' ---
@app.post("/process/{filename}")
async def process_file(filename: str):
    """
    Đây là Endpoint "Nhấn Nút Xử Lý".
    Nó đọc file từ 'input', "xử lý" (theo từng đoạn),
    và lưu kết quả vào 'output'.
    """
    source_path = os.path.join(INPUT_DIR, filename)
    dest_path = os.path.join(OUTPUT_DIR, filename)

    if not os.path.exists(source_path):
        raise HTTPException(status_code=404, detail="File không tồn tại trong 'input'")

    try:
        # Xử lý file theo từng đoạn (chunk)
        # Giả sử chúng ta xử lý file text (đổi thành chữ hoa)
        with open(source_path, "r", encoding="utf-8") as f_in:
            with open(dest_path, "w", encoding="utf-8") as f_out:
                while chunk := f_in.read(1024 * 1024): # Đọc 1MB text
                    # *** ĐÂY LÀ LOGIC XỬ LÝ CỦA BẠN ***
                    processed_chunk = chunk.upper() 
                    # ***********************************
                    f_out.write(processed_chunk)
        
        return {
            "message": f"Đã xử lý file '{filename}' thành công.",
            "output_file": dest_path
        }
    except Exception as e:
        # Xử lý lỗi nếu file không phải text, v.v.
        raise HTTPException(status_code=500, detail=f"Lỗi khi xử lý file: {str(e)}")


# --- Endpoint 3: Tải về file kết quả từ 'output' ---
@app.get("/download-output/{filename}")
async def download_output_file(filename: str):
    """
    Đây là bước "Lấy Thành Phẩm".
    Trả về một file cụ thể từ thư mục 'output'.
    """
    file_path = os.path.join(OUTPUT_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File kết quả không tồn tại trong 'output'")
        
    # FileResponse sẽ tự động stream file từ ổ đĩa
    # mà không cần đọc hết vào bộ nhớ.
    return FileResponse(
        path=file_path, 
        media_type='text/plain', 
        filename=filename # Tên file khi client tải về
    )

# Lệnh chạy: uvicorn main:app --reload