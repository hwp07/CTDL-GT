"""Phần 1 (AI-0): bộ kiểm thử đơn vị tự viết cho LinkedQueue, LinkedStack và LichSac (FR-01 – FR-03).
Chỉ dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng đợi rỗng"
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng đợi rỗng"
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_lay_het_them_lai():
    q = LinkedQueue()
    q.enqueue("X1")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("X2")
    q.enqueue("X3")
    assert q.size() == 2
    assert q.to_list() == ["X2", "X3"]
    assert q.dequeue() == "X2"
    assert q.dequeue() == "X3"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_tat_ca_vi_tri():
    # Hàng 1 phần tử
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("KHONG_CO") is False
    assert q1.size() == 1
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True
    assert q1.head is None and q1.tail is None and q1.size() == 0
    q1.enqueue("B")
    assert q1.to_list() == ["B"]

    # Rời ở đầu, cuối, trùng giá trị
    q2 = LinkedQueue()
    for x in ["A", "B", "C", "B", "D"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "B", "D"]
    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["B", "C", "B"]
    assert q2.tail.value == "B"
    q2.enqueue("E")
    assert q2.to_list() == ["B", "C", "B", "E"]
    assert q2.roi_hang("B") is True
    assert q2.to_list() == ["C", "B", "E"]
    assert q2.roi_hang("Z") is False
    assert q2.size() == 3


def test_stack_rong_ngoai_le_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for ham in (s.pop, s.peek):
        try:
            ham()
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"
        except IndexError as err:
            assert str(err) == "ngăn xếp rỗng"

    s.push(10)
    s.push(20)
    assert s.size() == 2
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None
    s.push(30)
    assert s.peek() == 30
    assert s.pop() == 30


def test_stack_mot_phan_tu_va_lay_het_them_lai():
    s = LinkedStack()
    s.push("A")
    assert s.size() == 1
    assert s.peek() == "A"
    assert s.pop() == "A"
    assert s.is_empty() is True
    assert s.size() == 0

    s.push("B")
    s.push("C")
    assert s.pop() == "C"
    assert s.pop() == "B"
    assert s.is_empty() is True


def test_lich_rong_va_loi_dat_huy():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng lịch"
    except ValueError as err:
        assert str(err) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_huy_dau_cuoi_va_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    assert lich.huy_lich("51K-111.11") is True
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-222.22"]

    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-222.22", "51K-333.33"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.lam_lai() is None


def test_lich_thao_tac_moi_xoa_lam_lai_nhung_loi_khong_xoa():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại không làm mất hàng chờ làm lại
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
        assert False
    except ValueError:
        pass
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Thao tác thành công mới làm mất các thao tác chờ làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

