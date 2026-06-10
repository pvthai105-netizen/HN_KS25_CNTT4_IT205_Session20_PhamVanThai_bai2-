# (1) Phân tích lỗi (Code Review) Hãy trả lời các câu hỏi sau:

# Giải thích chi tiết lỗi IndexError: tuple index out of range ở dòng r = p[2]. Tại sao đối với "Levi" thì dòng code này chạy được, nhưng đến "SofM" thì lại sập?
# vì với levi thì có đủ 3 phẩn là tên số trận và mmr với SofM thì chỉ có 2 phần tử nên phần khi gọi thì phần kia không có nên bị lỗi nằm ngoài phạm vi mảng

# Giả sử ban tổ chức sửa lại dữ liệu của "SofM" thành ("SofM", 150, 2800) để chương trình chạy tiếp. Khi vòng lặp chạy đến "Optimus", chương trình sẽ sập ở dòng nào? Tên của lỗi (Exception) in ra trên Console lúc này sẽ là gì? (Gợi ý: chú ý hàm int()).
# chương trình vẫn lỗi vì  Optimus thì dữ liệu thứ 3 đang là "N/A" mà trong phép tính để tính tiền thưởng lại viết int(r) dữ liệu là str("N/A") thì không thể convert về dạng số nguyên được lỗi sẽ là ValueError: invalid literal for int() with base 10: 'N/A'

# Kỹ năng Debug: Nếu bạn chèn thêm lệnh print("Đang xử lý:", p) vào ngay dưới dòng for p in ds:, nó sẽ giúp ích gì cho bạn trong việc tìm ra nguyên nhân gây lỗi trước khi chương trình sập?
# thêm lệnh print("Đang xử lý:", p) vào ngay dưới dòng for p in ds sẽ giúp hệ thống phát hiện ra đang sai ở đâu ở tuyển thủ nào xác định lỗi ngay lập tức, người xem k phải đoán lỗi ở đâu

# Đánh giá về cách đặt tên biến ds, p, t, m, r, b. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì?
# cách đặt tên biến như trên là không ổn rất khó hiểu không biểu thị được ý nghĩa của biến muốn đặt đặt lại tên biến: theo thứ tự lần lượt là player_records, record, name, matches, mmr, bonus
# sửa lại code 
# Hàm tính bonus riêng (Modular)
def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),            
    ("Optimus", 100, "N/A")
]


def process_records(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in records:
        try:
            print("Đang xử lý:", record)
            name = record[0]
            matches = record[1]
            mmr = record[2]

            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            print(f"{record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")

        except ValueError:
            print(f"{record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")

        except Exception as e:
            print(f"{record[0]}: Lỗi không xác định - {e}")

        continue

process_records(player_records)