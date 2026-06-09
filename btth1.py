current_playlist = []


def get_menu_choice(prompt, min_val, max_val):
    while True:
        raw = input(prompt)
        if not raw.strip().isdigit():
            print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
            continue
        choice = int(raw.strip())
        if choice < min_val or choice > max_val:
            print(f"Lựa chọn phải từ {min_val} đến {max_val}, vui lòng nhập lại.")
            continue
        return choice


def normalize_and_display_song(song_title_raw, artist_name_raw, genres_string_raw):
    song_title = song_title_raw.strip().title()
    artist_name = artist_name_raw.strip().upper()
    genre_list = [g.strip() for g in genres_string_raw.split(",")]

    print("\nThông tin bài hát sau khi chuẩn hóa:")
    print(f"Tên bài hát: {song_title}")
    print(f"Nghệ sĩ: {artist_name}")
    print(f"Danh sách thể loại: {genre_list}")
    print(f"Số lượng thể loại: {len(genre_list)}")

    return f"{song_title} - {artist_name}"


def input_song_info():
    song_title_raw = input("Nhập tên bài hát: ")
    if not song_title_raw.strip():
        print("\nTên bài hát và Nghệ sĩ không được để trống.")
        return None, None, None

    artist_name_raw = input("Nhập tên nghệ sĩ: ")
    if not artist_name_raw.strip():
        print("\nTên bài hát và Nghệ sĩ không được để trống.")
        return None, None, None

    genres_string_raw = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
    return song_title_raw, artist_name_raw, genres_string_raw


def add_new_song():
    global current_playlist

    print("\n--- THÊM BÀI HÁT MỚI ---")
    song_title_raw, artist_name_raw, genres_string_raw = input_song_info()
    if song_title_raw is None:
        return

    song_entry = normalize_and_display_song(song_title_raw, artist_name_raw, genres_string_raw)
    current_playlist.append(song_entry)
    print(f"\nĐã thêm bài hát vào Playlist: {song_entry}")


def insert_song():
    global current_playlist

    print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")
    raw_index = input("Nhập vị trí index muốn chèn: ").strip()

    insert_at_end = False
    if not raw_index.lstrip("-").isdigit():
        print("\nVị trí chèn không hợp lệ.")
        print("Bài hát sẽ được thêm vào cuối Playlist.\n")
        insert_at_end = True
    else:
        insert_index = int(raw_index)
        if insert_index < 0 or insert_index > len(current_playlist):
            print("\nVị trí chèn không hợp lệ.")
            print("Bài hát sẽ được thêm vào cuối Playlist.\n")
            insert_at_end = True

    song_title_raw, artist_name_raw, genres_string_raw = input_song_info()
    if song_title_raw is None:
        return

    song_entry = normalize_and_display_song(song_title_raw, artist_name_raw, genres_string_raw)

    if insert_at_end:
        current_playlist.append(song_entry)
        print(f"\nĐã thêm bài hát vào cuối Playlist: {song_entry}")
    else:
        current_playlist.insert(insert_index, song_entry)
        print(f"\nĐã chèn bài hát vào vị trí index {insert_index}: {song_entry}")


def remove_song_by_name():
    global current_playlist

    print("\n--- XÓA BÀI HÁT THEO TÊN ---")
    song_name = input("Nhập chính xác tên bài hát cần xóa: ")

    if song_name in current_playlist:
        current_playlist.remove(song_name)
        print(f"\nĐã xóa bài hát khỏi Playlist: {song_name}")
    else:
        print("\nBài hát không tồn tại trong Playlist.")


def pop_last_song():
    global current_playlist

    print("\n--- XÓA BÀI HÁT CUỐI CÙNG ---")
    if len(current_playlist) == 0:
        print("Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
        return

    removed_song = current_playlist.pop()
    print(f"Đã xóa bài hát cuối cùng: {removed_song}")


def view_playlist():
    print("\n--- PLAYLIST HIỆN TẠI ---")
    if len(current_playlist) == 0:
        print("Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
        return

    for i in range(len(current_playlist)):
        print(f"{i + 1}. {current_playlist[i]}")

    print("-------------------------")
    print(f"Tổng số bài hát hiện có: {len(current_playlist)}")


def manage_playlist():
    while True:
        print("\n========== QUẢN LÝ DANH SÁCH PHÁT ==========")
        print("1. Chèn bài hát vào vị trí bất kỳ")
        print("2. Xóa bài hát theo tên chính xác")
        print("3. Xóa bài hát cuối cùng")
        print("4. Xem Playlist")
        print("5. Quay lại menu chính")
        print("============================================")

        sub_choice = get_menu_choice("Chọn chức năng con (1-5): ", 1, 5)

        match sub_choice:
            case 1:
                insert_song()
            case 2:
                remove_song_by_name()
            case 3:
                pop_last_song()
            case 4:
                view_playlist()
            case 5:
                break


def replace_case_insensitive(original, search_kw, replace_kw):
    result = ""
    original_lower = original.lower()
    search_lower = search_kw.lower()
    search_len = len(search_lower)
    i = 0

    while i < len(original):
        if original_lower[i:i + search_len] == search_lower:
            result += replace_kw
            i += search_len
        else:
            result += original[i]
            i += 1

    return result


def search_and_replace():
    global current_playlist

    print("\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---")
    if len(current_playlist) == 0:
        print("Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
        return

    search_keyword = input("Nhập từ khóa cần tìm: ")
    replace_keyword = input("Nhập từ khóa thay thế: ")

    replace_count = 0
    changed_songs = []

    for i in range(len(current_playlist)):
        original = current_playlist[i]
        if search_keyword.lower() in original.lower():
            updated = replace_case_insensitive(original, search_keyword, replace_keyword)
            changed_songs.append((original, updated))
            current_playlist[i] = updated
            replace_count += 1

    if replace_count == 0:
        print("\nKhông tìm thấy bài hát nào chứa từ khóa này.")
    else:
        print("\nCác bài hát đã được thay đổi:")
        for idx in range(len(changed_songs)):
            old_name, new_name = changed_songs[idx]
            print(f"{idx + 1}. {old_name}  ->  {new_name}")
        print(f"\nTổng số lần thay thế thành công: {replace_count}")

while True:
    print("========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
    print("1. Thêm bài hát mới & Phân tích dữ liệu")
    print("2. Quản lý danh sách phát")
    print("3. Tìm kiếm và thay thế tên bài hát")
    print("4. Sắp xếp danh sách phát")
    print("5. Thoát chương trình")
    print("=======================================================")

    main_choice = get_menu_choice("Chọn chức năng (1-5): ", 1, 5)

    match main_choice:
        case 1:
            add_new_song()
        case 2:
            manage_playlist()
        case 3:
            search_and_replace()
        case 4:
            pass
        case 5:
            print("\nDữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation.")
            break