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
    muon_thiet_bi("TB01", "SV01", 3)
    muon_thiet_bi("TB02", "SV02", 5)
    print("Tổng số thiết bị đang mượn:", xem_dang_muon())  # 2

    print("Trả TB01 sau 5 ngày (trễ 2 ngày):", tra_thiet_bi("TB01", 5))    # 2000
    print("Trả TB02 sau 4 ngày (đúng hạn):", tra_thiet_bi("TB02", 4))      # 0
    print("Trả TB03 (chưa mượn):", tra_thiet_bi("TB03", 1))                # -1
    print("Trả TB99 (không có):", tra_thiet_bi("TB99", 1))                 # -1
    print("Mượn lại TB01 sau khi trả:", muon_thiet_bi("TB01", "SV03", 2))  # True