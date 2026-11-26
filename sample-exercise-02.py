# Điểm chậm chính để bạn tối ưu:
# 1. Hai vòng lặp lồng nhau i, j kết hợp với vòng lặp 
# kiểm tra already_added tạo ra độ phức tạp $O(n^2)$.
# 2. Khi tối ưu bằng cấu trúc set hoặc dict (đếm tần suất trong 
# 1 lượt duyệt $O(n)$), thời gian chạy cho 5,000 phần tử sẽ giảm 
# từ hàng trăm mili-giây xuống dưới 1 mili-giây.

# Nhập module timeit từ thư viện chuẩn Python để đo tốc độ thực thi
import timeit

# Định nghĩa hàm tìm các phần tử trùng lặp theo cách tối ưu O(n)
def find_duplicates_fast(arr):
    # Tạo dict lưu số lần xuất hiện của từng phần tử (tra cứu trung bình O(1))
    counts = {}
    # Tạo list lưu kết quả trùng lặp theo đúng thứ tự xuất hiện lần trùng đầu tiên
    duplicates = []
    # Tạo set lưu các phần tử đã đưa vào duplicates để tránh kiểm tra trùng trên list
    added = set()

    # Duyệt qua từng phần tử một lần duy nhất -> O(n)
    for item in arr:
        # Tăng biến đếm của item thêm 1 (nếu chưa có thì mặc định là 0)
        new_count = counts.get(item, 0) + 1
        # Cập nhật lại số lần xuất hiện vào dict counts
        counts[item] = new_count

        # Nếu item xuất hiện lần thứ 2 và chưa có trong tập added
        if new_count == 2 and item not in added:
            # Đánh dấu item đã được ghi nhận là trùng lặp
            added.add(item)
            # Thêm item vào danh sách kết quả cuối cùng
            duplicates.append(item)

    # Trả về danh sách các phần tử bị trùng
    return duplicates


# --- TEST CASE & ĐO THỜI GIAN BẰNG TIMEIT ---

# 1. Test kiểm tra tính đúng đắn trên mảng nhỏ
sample = [4, 2, 7, 2, 9, 4, 4, 1]
print("Duplicates found:", find_duplicates_fast(sample))

# 2. Tạo mảng test 5,000 phần tử có nhiều giá trị lặp lại
test_data = []
for k in range(5000):
    test_data.append(k % 500)

# 3. Đo thời gian chạy hàm 5 lần bằng timeit.timeit
runs = 5
total_time = timeit.timeit(lambda: find_duplicates_fast(test_data), number=runs)
print(f"Total time ({runs} runs): {total_time:.6f}s")
print(f"Average time per run: {total_time / runs:.6f}s")