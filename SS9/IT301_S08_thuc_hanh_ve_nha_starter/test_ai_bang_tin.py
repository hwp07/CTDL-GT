"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


# --- Các test trường hợp biên bổ sung (Phần C) ---


def test_em_remove_all_empty():
    board = NoticeBoard()
    assert remove_all(board, "TB1") == 0
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_remove_all_adjacent():
    board = chain(["TB1", "KT1", "KT1", "TB2"])
    assert remove_all(board, "KT1") == 2
    assert board.to_text() == "TB1 -> TB2 -> None"
    assert board.head.value == "TB1"
    assert board.tail.value == "TB2"
    assert board.size == 2


def test_em_remove_all_at_tail():
    board = chain(["TB1", "TB2", "KT9"])
    assert remove_all(board, "KT9") == 1
    assert board.to_text() == "TB1 -> TB2 -> None"
    assert board.tail.value == "TB2"
    assert board.size == 2


def test_em_remove_all_every_node():
    board = chain(["TB5", "TB5", "TB5"])
    assert remove_all(board, "TB5") == 3
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_count_with_prefix_all_match():
    assert count_with_prefix(chain(["KT1", "KT2", "KT3"]), "KT") == 3
    assert count_with_prefix(chain(["TB1", "TB2"]), "KT") == 0


def test_em_oldest_empty():
    assert oldest(NoticeBoard()) is None


def test_em_oldest_single_node():
    assert oldest(chain(["TB101"])) == "TB101"