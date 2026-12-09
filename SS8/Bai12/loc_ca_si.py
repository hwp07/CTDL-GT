"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    @staticmethod
    def _normalize_artist(artist):
        """Chuẩn hóa tên ca sĩ: xóa khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    @staticmethod
    def _extract_artist(song_value):
        """Lấy tên ca sĩ (phần thứ ba) từ chuỗi 'MÃ_BÀI - TÊN_BÀI - CA_SĨ'."""
        parts = song_value.split(" - ")
        return parts[2] if len(parts) >= 3 else ""

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()
        clean_artist = self._normalize_artist(artist)

        song_str = f"{clean_code} - {clean_title} - {clean_artist}"
        new_node = Node(song_str)

        if self.tail is None:
            # Danh sách trống: head và tail cùng trỏ tới node đầu tiên
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail hiện tại và cập nhật tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_str}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        target_artist = self._normalize_artist(artist)
        count = 0
        current = self.head

        while current is not None:
            if self._extract_artist(current.value) == target_artist:
                count += 1
            current = current.next

        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        target_artist = self._normalize_artist(artist)
        removed_count = 0
        prev = None
        current = self.head

        while current is not None:
            if self._extract_artist(current.value) == target_artist:
                next_node = current.next

                if prev is None:
                    # Gỡ node ở đầu danh sách: cập nhật lại head
                    self.head = next_node
                else:
                    # Gỡ node ở giữa hoặc cuối: nối node trước bỏ qua node hiện tại
                    prev.next = next_node

                if next_node is None:
                    # Node vừa gỡ nằm ở cuối danh sách: lùi tail về prev
                    self.tail = prev

                self.size -= 1
                removed_count += 1
                # Bước current sang node kế tiếp, giữ nguyên prev để xét bài vừa đôn lên
                current = next_node
            else:
                # Giữ node hiện tại: tiến đồng thời cả prev và current
                prev = current
                current = current.next

        if removed_count == 0:
            return f"Không có bài nào của {target_artist}."
        return f"Đã bỏ {removed_count} bài của {target_artist}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        index = 1
        current = self.head
        while current is not None:
            lines.append(f"{index}. {current.value}")
            index += 1
            current = current.next

        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)