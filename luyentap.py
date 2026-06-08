


list_students = [
    {"id": "SV01", "name": "Nguyen Van A", "match": 8.5, "physical": 7.0, "chemistry": 9.0, "ave": 8.17, "rate": "Gioi"}
]
def show_list_students():
    print("---Danh sach sinh vien---")
    for i in list_students:
      print(f"Ma sinh vien: {i['id']}, ten sinh vien: {i['name']}, Diem toan: {i['match']}, Diem li: {i['physical']}, Diem hoa: {i['chemistry']}, Diem trung binh: {i['ave']}, Xep loai: {i['rate']}")
def add_students():

    new_id_student = input("Nhap ma sinh vien moi: ")
    check = False
    for i in list_students:
        if i["id"] == new_id_student:
            check = True
            break
        if check:
                print("Ma sinh vien da ton tai")
                continue
        new_name = input("Nhap ten sinh vien moi: ")
        new_match = float(input("Nhap diem toan sinh vien: "))
        new_phy = float(input("Nhap diem vat li sinh vien: "))
        new_che = float(input("Nhap diem hoa sinh vien: "))
        new_ave = (new_match + new_phy + new_che) / 3
        new_rate =""
        if new_ave >= 8.0:
            new_rate = "Gioi"
        elif new_ave >= 7.0:
            new_rate = "Kha"
        elif new_ave >= 5.0:
            new_rate = "Trung binh"
        else:
            new_rate = "Yeu"
        new_student = {"id": new_id_student, "name": new_name, "match": new_match, "physical": new_phy, "chemistry": new_che, "ave": new_ave, "rate": new_rate}
        list_students.append(new_student)
        print("Them thanh cong")

def update_student():
    id_student_update = input("Nhap ma sinh vien can cap nhat: ")
    check = False
    for i in list_students:
        if i["id"] == id_student_update:
            check = True
            break
    if check:
        print("Cap nhat thong tin sinh vien")


        up_name = input("Nhap ten sinh vien: ")
        up_match = float(input("Nhap diem toan:"))
        up_phy = float(input("Nhap diem li:"))
        up_che = float(input("Nhap diem hoa: "))
        for i in list_students:
         i["name"] = up_name
         i["match"] = up_match
         i["physical"] = up_phy
         i["chemistry"] = up_che
         print("Cap nhat thanh cong")
def delete_student():
    id_student_delete = input("Nhap ma sinh vien can xoa: ")
    check = False
    for i in list_students:
        if i["id"] == id_student_delete:
            check = True
            break
    if check:
        list_students.remove(i)
        print("Xoa thanh cong")
    else:
        print("Xoa khong thanh cong")
def search_student():
    id_student_search = input("Nhap ma sinh vien can tim: ")
    check = False
    for i in list_students:
        if i["id"] == id_student_search:
            check = True
            break
    if check:
        print("Thong tin sinh vien:")
        print(f"Ma sinh vien: {i['id']}, ten sinh vien: {i['name']}, Diem toan: {i['match']}, Diem li: {i['physical']}, Diem hoa: {i['chemistry']}, Diem trung binh: {i['ave']}, Xep loai: {i['rate']}")
    else:
        print("Khong tim thay sinh vien")


def main():
    while True:
        choice = input('''
--- Danh sach menu ---
1. Hien thi danh sach sinh vien
2. Tiep nhan sinh vien
3. Cap nhat sinh vien
4. Xoa sinh vien
5. Tim kiem sinh vien
6. Thong ke diem trung binh
7. Xep loai hoc luc
8. Thoat
----------------------
 => Moi ban lua chon muc:  ''')
        match choice:
            case '1':
                show_list_students()
            case '2':
                add_students()
            case '3':
                update_student()
            case '4':
                delete_student()
            case '5':
                search_student()
            case '8':
                print("Da thoat chuong trinh")
            case _:
                print("Lua chon khong hop le")

main()








