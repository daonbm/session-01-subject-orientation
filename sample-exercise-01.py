import timeit

# Định nghĩa hàm tìm các phần tử xuất hiện nhiều hơn 1 lần (làm theo cách chậm O(n^2))
def find_duplicates_slow(arr):
    duplicates = []
    n = len(arr)

    for i in range(n):
        # Vòng lặp trong duyệt lại các phần tử đứng sau vị trí i để so sánh
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                # Kiểm tra xem phần tử này đã có trong danh sách duplicates chưa (tốn thêm O(n))
                already_added = False
                # Duyệt qua từng phần tử đã lưu trong duplicates
                for item in duplicates:
                    # Nếu đã tồn tại thì bật cờ already_added
                    if item == arr[i]:
                        already_added = True
                        break
                # Nếu chưa từng thêm thì mới thêm vào danh sách kết quả
                if not already_added:
                    duplicates.append(arr[i])

    # Trả về danh sách các phần tử trùng lặp
    return duplicates


# --- TEST CASE & ĐO THỜI GIAN BẰNG TIMEIT ---

# 1. Test kiểm tra tính đúng đắn trên mảng nhỏ
sample = [4, 2, 7, 2, 9, 4, 4, 1]
print("Duplicates found:", find_duplicates_slow(sample))

# 2. Tạo mảng test 5,000 phần tử có nhiều giá trị lặp lại
test_data = []
for k in range(5000):
    test_data.append(k % 500)

# 3. Đo thời gian chạy hàm 5 lần bằng timeit.timeit và tính thời gian trung bình mỗi lần
runs = 5
total_time = timeit.timeit(lambda: find_duplicates_slow(test_data), number=runs)
print(f"Total time ({runs} runs): {total_time:.4f}s")
print(f"Average time per run: {total_time / runs:.4f}s")