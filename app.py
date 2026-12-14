HOC_PHI = 10000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_tien = 0
    for item in lop:
        so_luong = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']}: {so_luong}/{item['si_so']}")
        tong_tien += so_luong * HOC_PHI
    return tong_tien


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if lop_cu == lop_moi:
        return False

    item_cu = None
    item_moi = None
    for item in lop:
        if item["ma"] == lop_cu:
            item_cu = item
        if item["ma"] == lop_moi:
            item_moi = item

    if item_cu is None or item_moi is None:
        return False

    if ma_sv not in item_cu["ds_sv"]:
        return False

    if len(item_moi["ds_sv"]) >= item_moi["si_so"] or ma_sv in item_moi["ds_sv"]:
        return False

    item_cu["ds_sv"].remove(ma_sv)
    item_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print("Đăng ký L01:", dang_ky("L01", "25S1020050"))
    print("Chuyển lớp L01 -> L02:", chuyen_lop("25S1020050", "L01", "L02"))
    print("Tổng học phí:", xem_lop())
