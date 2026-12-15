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
pass 
if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print("Mượn TB01 (lần 1):", muon_thiet_bi("TB01", "SV01", 3))      # True
    print("Mượn TB01 (đang mượn):", muon_thiet_bi("TB01", "SV02", 2))  # False
    print("Mượn TB99 (không có):", muon_thiet_bi("TB99", "SV01", 2))   # False