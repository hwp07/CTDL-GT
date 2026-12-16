"""Phần 1 (AI-0): lịch khám trong ngày có Hoàn tác và Làm lại."""
from SS9.Bai5.kiem_tra import push
from ctdl import LinkedStack


class LichKham:
    def __init__(self):
        self.ds_lich = []              # mã bệnh nhân theo thứ tự lượt khám
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, ma_bn):
        """Thêm ma_bn vào cuối danh sách, ghi ("dat", ma_bn).
        Đã có trong danh sách thì báo ValueError("Bệnh nhân đã có lịch khám"), không ghi gì."""
        if ma_bn in self.ds_lich:
            raise ValueError("Bệnh nhân đã có lịch khám")

        self.ds_lich.append(ma_bn)
        self._lich_su.push("dat", ma_bn)
        self._lam_lai.clear()

    def huy_lich(self, ma_bn):
        """Bỏ ma_bn khỏi danh sách, ghi ("huy", ma_bn, vi_tri), trả True. Không có thì trả False."""
        if ma_bn not in self.ds_lich:
            return False

        vi_tri = self.ds_lich.index(ma_bn)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push("huy", ma_bn, vi_tri)
        self._lam_lai.clear()

        return True
        

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả mã bệnh nhân.
        Không có thì trả None."""
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        benh_nhan = thao_tac[1]

        if loai == "dat":
            if self.ds_lich and self.ds_lich[-1] == benh_nhan:
                self.ds_lich.pop()
            else:
                self.ds_lich.remove(benh_nhan)
        else:
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, benh_nhan)

        self._lam_lai.push(thao_tac)
        return benh_nhan

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả mã bệnh nhân. Không có thì trả None."""
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        benh_nhan = thao_tac[1]

        if loai == "dat":
            self.ds_lich.append(benh_nhan)
        else:
            vi_tri = thao_tac[2]
            self.ds_lich.pop(vi_tri)

        self._lich_su.push(thao_tac)
        return benh_nhan
