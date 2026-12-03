# Tìm vị trí xuất hiện đầu tiên của x trong mảng
def tim_vi_tri_xuat_hien(x, list, index = 0):
    if index >= len(list):
        return None

    if list[index] == x:
        return index
    
    return tim_vi_tri_xuat_hien(x, list, index + 1)
