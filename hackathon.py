assets = [
    {
        "id": "TS001",
        "name":"May tinh Dell XPS 15",
        "phongban":"Phòng công nghệ",
        "fisrt_price": 35000000,
        "year": 5,
        "year_thucte": 2,
        "gtritsanconlai": 21000000,
        "trangthai": "Khấu hao nhanh"
    }
]
def display_asset(assets):
    if len(assets) == 0:
        print("Danh sách rỗng!")
        return
    print(f"{'Mã TS':<7} {'Tên tài sản':<25} {'Người sử dụng':<15} {'Nguyên giá':<15} {'Năm hữu ích':<15} {'Năm đã khấu hao':<15} {'Giá trị còn lại':<15} {'Trạng thái':<10}")
    for asset in assets:
        print(f"{asset["id"]:<7} {asset["name"]:<25} {asset["phongban"]:<15} {asset["fisrt_price"]:<15} {asset["year"]:<15} {asset["year_thucte"]:<15} {asset["gtritsanconlai"]:<15} {asset["trangthai"]:<10}")
    
def tu_dong_tinh_toan_gtri_con_lai(fisrt_price, year,year_thucte):
    for asset in assets:
        khau_hao_tbinh = fisrt_price / year
        
    return  fisrt_price - (khau_hao_tbinh * year_thucte)
def phan_loai_trang_thai_khau_hao(year_thucte, year):
    
        ty_le =  year_thucte / year
        if ty_le == 0:
            return "Mới mua"
        elif ty_le <= 0.3:
            return "Ổn định"
        elif ty_le <= 1:
            return "Khấu hao nhanh"
        else:
            return "Hết khấu hao" 
def add_assets(assets):
    id_input =input("Mời bạn nhập mã TS: ")
    if id_input == "":
       print("Không được để trống ID!")
       return
    for asset in assets:
        if asset["id"] == id_input:
            print("Mã bị trùng")
    name_input = input("Nhập tên tài sản: ")
    if  name_input == "":
       print("Không được để trống tên!")
       return
    phong = input("Nhập phòng ban sử dụng: ")
    if phong == "":
       print("Không được để trống tên!")
       return
    fisrt_price = int(input("Nhập nguyên giá mua ban đầu: "))
    year = int(input("Nhập số năm sử dụng hữu ích"))
    year_thucte = int(input("Nhập số năm thực tế đã khấu hao"))
    gtritsanconlai = tu_dong_tinh_toan_gtri_con_lai(fisrt_price, year,year_thucte)
    trangthai = phan_loai_trang_thai_khau_hao(year_thucte, year)
    new_asset = {
        "id":  id_input,
        "name":name_input,
        "phongban":phong,
        "fisrt_price":  fisrt_price,
        "year":year,
        "year_thucte": year_thucte,
        "gtritsanconlai": gtritsanconlai,
        "trangthai": trangthai 
    }
    assets.append(new_asset)
    print("Thêm mới thành công")
def update_assets(assets):
      id_input =input("Mời bạn nhập mã TS cần cập nhật: ")
      if id_input == "":
       print("Không được để trống ID!")
       return
      for asset in assets:
             if asset["id"] == id_input:
                 asset["phongban"] = input("Nhập người/phòng ban sử dụng mới: ")
                 asset["fisrt_price"] = input("Nhập  nguyên gúa mua ban đầu mới:  ")
                 asset["year"] = input("Nhập số năm sử dụng hữu ích mới")
                 asset["year_thucte"] = input ("Nhập số năm thực tế đã khấu hao ")
                 assets["gtritsanconlai"] = tu_dong_tinh_toan_gtri_con_lai(asset["fisrt_price"], asset["year"],asset["year_thucte"] )
                 assets["trangthai"] = phan_loai_trang_thai_khau_hao( asset["year_thucte"] , asset["year"])
                 print("Cập nhật thành công!")
def delete_assets(assets):
     id_input =input("Mời bạn nhập mã TS cần xóa: ")
     if id_input == "":
        print("Không được để trống ID!")
        return
     for asset in assets:
        if asset["id"] == id_input:
            confirm = input("Bạn có chắc chắn muốn xóa tài sản này khỏi danh mục không( Y/N)")
            if confirm == "Y":
                assets.remove(asset)
                print("Đã xóa thành công!")
def tim_kiem(assets):
    key = input("Mời bạn nhập từ khóa tìm kiếm theo id hoặc tên")
    



            
            
                 
                 
    
    
    
       
while True:
    print("""
==================MENU=================
1. Hiển thị danh sách tài sản
2. Khai báo tài sản mới
3. Cập nhật thời gian khấu hao
4. Xóa tài sản khỏi danh mục
5. Tìm kiếm tài sản
6. Thống kê trạng thái tài sản
7. Tính toán khấu hao tự động
8. Thoát chương trình
  """)
    choice = input("Mời bạn nhập lựa chọn: ")
    match choice:
        case "1":
            display_asset(assets)
        case "2":
            add_assets(assets)
        case "3":
            update_assets(assets)
        case "4":
            delete_assets(assets)
        # case "5":
        # case "6":
        case "7":
            
            
        case "8":
            print("Thoát chương trình")
            break
        case _:
            print("Vui lòng nhập từ 1 - 8! ")