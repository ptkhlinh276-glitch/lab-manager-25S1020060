MUC_PHAT = 1000 
thiet_bi = [ 
{"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0}, 
{"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0}, 
{"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0}, 
] 
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                tb["nguoi_muon"] = ma_sv
                tb["so_ngay"] = so_ngay
                return True
            return False
    return False
def xem_dang_muon():
    dem = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(
                f"- {tb['ma']} | {tb['ten']} | "
                f"Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
            )
            dem += 1
    return dem 
def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            qua_han = so_ngay_giu - tb["so_ngay"]
            tien_phat = qua_han * MUC_PHAT if qua_han > 0 else 0
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1 
if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print("Mượn TB01 (lần 1):", muon_thiet_bi("TB01", "SV01", 3))
    print("Mượn TB02:", muon_thiet_bi("TB02", "SV02", 5))
    so_luong = xem_dang_muon()
    print("Tổng số thiết bị đang mượn:", so_luong)  # 2