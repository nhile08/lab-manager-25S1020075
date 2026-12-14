MUC_PHAT = 6000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    if so_ngay <= 0:
        return False
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                tb["nguoi_muon"] = ma_sv
                tb["so_ngay"] = so_ngay
                return True
            return False
    return False


def xem_dang_muon():
    so_luong = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(
                f"{tb['ma']} - {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
            )
            so_luong += 1
    return so_luong

def xem_dang_muon():
    so_luong = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(
                f"{tb['ma']} - {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
            )
            so_luong += 1
    if so_luong == 0:
        print("Không có thiết bị nào đang được mượn.")
    return so_luong

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            if so_ngay_giu > tb["so_ngay"]:
                tien_phat = (so_ngay_giu - tb["so_ngay"]) * MUC_PHAT
            else:
                tien_phat = 0
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1

def tra_thiet_bi(ma_tb, so_ngay_giu):
    if so_ngay_giu < 0:
        return -1
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            if so_ngay_giu > tb["so_ngay"]:
                tien_phat = (so_ngay_giu - tb["so_ngay"]) * MUC_PHAT
            else:
                tien_phat = 0
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1