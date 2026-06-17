import logging
import os

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]

logging.basicConfig(
    filename="tournament_app.log",
    filemode="a",
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)


def display_matches(match_list):
    logging.info("User viewed the match list.")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái"
    )
    print("-" * 70)

    for match in match_list:
        try:
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            status = match["status"]

            score_str = f"{score_a}-{score_b}"
            print(
                f"{match_id:<10} | {team_a:<15} | {team_b:<15} | {score_str:<7} | {status}"
            )
        except KeyError as e:
            logging.error(f"Dữ liệu trận đấu lỗi, thiếu trường: {e}")
            print(f"[Lỗi hệ thống]: Bản ghi trận đấu thiếu thông tin {e}")


def add_match(match_list):
    print("--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def _get_valid_score(team_label):
    while True:
        try:
            score_input = input(f"Nhập điểm {team_label}: ").strip()
            score = int(score_input)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")


def update_score(match_list):
    print("--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break

    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(
        f"Trận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})"
    )

    score_a = _get_valid_score(f"Đội A ({target_match['team_a']})")
    score_b = _get_valid_score(f"Đội B ({target_match['team_b']})")

    if score_a == 0 and score_b == 0:
        confirm = (
            input(
                "Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
            )
            .strip()
            .lower()
        )
        if confirm == "y":
            target_match["status"] = "Completed"
        else:
            target_match["status"] = "Pending"
    else:
        target_match["status"] = "Completed"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match):
    if match.get("status") != "Completed":
        return "Not Started"

    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)

    if score_a > score_b:
        return match.get("team_a", "Unknown")
    elif score_b > score_a:
        return match.get("team_b", "Unknown")
    else:
        return "Draw"


def generate_report(match_list):
    print("--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0

    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(
                f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}"
            )
            completed_count += 1

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"Tổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")

while True:
        print("===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            print("Hệ thống đang đóng. Tạm biệt!")
            logging.info("Tournament Management System closed safely.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
            logging.warning(f"Invalid menu choice selected: '{choice}'")
