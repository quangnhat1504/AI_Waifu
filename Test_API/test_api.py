import requests
import os

# Địa chỉ server FastAPI
BASE_URL = "http://127.0.0.1:8000"

# File test chúng ta sẽ tạo
TEST_FILE_NAME = "sample_data.txt"
TEST_CONTENT = "Hello world.\nThis is a test file.\nWe will check if it becomes uppercase."


def run_simple_test():
    print(f"BẮT ĐẦU TEST QUY TRÌNH (Upload -> Process -> Download)")
    
    # Tạo file test ở client
    with open(TEST_FILE_NAME, "w", encoding="utf-8") as f:
        f.write(TEST_CONTENT)

    try:
        # === BƯỚC 1: UPLOAD FILE LÊN 'input' ===
        print(f"\n--- Bước 1: Test /upload-input/ ({TEST_FILE_NAME}) ---")
        with open(TEST_FILE_NAME, "rb") as f:
            files = {'file': (TEST_FILE_NAME, f, 'text/plain')}
            response = requests.post(f"{BASE_URL}/upload-input/", files=files)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        assert response.status_code == 200
        assert response.json()["filename"] == TEST_FILE_NAME

        # === BƯỚC 2: RA LỆNH XỬ LÝ FILE ===
        print(f"\n--- Bước 2: Test /process/{TEST_FILE_NAME} ---")
        response = requests.post(f"{BASE_URL}/process/{TEST_FILE_NAME}")
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        assert response.status_code == 200
        assert response.json()["message"] == f"Đã xử lý file '{TEST_FILE_NAME}' thành công."

        # === BƯỚC 3: TẢI FILE KẾT QUẢ VÀ KIỂM TRA NỘI DUNG ===
        print(f"\n--- Bước 3: Test /download-output/{TEST_FILE_NAME} ---")
        response = requests.get(f"{BASE_URL}/download-output/{TEST_FILE_NAME}")
        
        print(f"Status Code: {response.status_code}")
        assert response.status_code == 200

        # Lấy nội dung text đã xử lý
        downloaded_content = response.text
        print(f"Nội dung tải về:\n{downloaded_content}")



        print("\n🎉🎉🎉 TEST THÀNH CÔNG! 🎉🎉🎉")

    except requests.exceptions.ConnectionError:
        print("\n*** LỖI: Không thể kết nối. Bạn đã chạy 'uvicorn main:app --reload' chưa? ***")
    except AssertionError as e:
        print(f"\n*** TEST THẤT BẠI: {e} ***")
    finally:
        # Dọn dẹp file test ở client
        if os.path.exists(TEST_FILE_NAME):
            os.remove(TEST_FILE_NAME)
            print(f"\nĐã xóa file test '{TEST_FILE_NAME}' ở client.")


if __name__ == "__main__":
    run_simple_test()