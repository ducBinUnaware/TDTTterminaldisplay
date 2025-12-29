class Student:
    def __init__(self,msv : int,name : str,gender : str,namecl : str,point : float):
        self.msv=msv
        self.name=name
        self.gender=gender
        self.namecl=namecl
        self.point=point
    def __str__(self):
        return f"| {self.msv} | {self.name} | Gender: {self.gender}| Class: {self.namecl}| PointTDTT: {self.point}\n"
class manageStudent:
    def __init__(self):
        self.liststudent=[]
    def add(self):
        print("------Nhap thong tin sinh vien------")
        try:
            msv=int(input("Nhap ma sinh vien: "))
        except:
            print("Du lieu khong hop le!!")
            return
        for i in self.liststudent:
            if i.msv==msv:
                print("Ma sinh vien da ton tai!!!!!")
                return
        name=input("Nhap ten sinh vien: ")
        gender=input("Nhap gioi tinh sinh vien: ")
        if not (gender=="Nam" or gender=="Nu"):
            print("Du lieu khong hop le!!")
            return
        classs=input("Nhap lop cua sinh vien: ")
        try:
            point=float(input("Nhap diem tu duy tinh toan cua sinh vien: "))
        except:
            print("Du lieu khong hop le!!")
            return
        newstudent=Student(msv,name,gender,classs,point)
        self.liststudent.append(newstudent)
        print("-------------------------------")
        print("|  Them sinh vien thanh cong! |")
        print("-------------------------------")
    def hienthi(self):
        if (len(self.liststudent)!=0):
            for i in range(1,len(self.liststudent)+1):
                print(f"{i}.{self.liststudent[i-1]}")
        else:
            print("Danh sach sinh vien trong :((")
    def findid(self):
        try:
            msv=int(input("Nhap ma sinh vien: "))
        except:
            print("Du lieu khong hop le!!")
            return
        for sv in self.liststudent:
            if sv.msv==msv:
                print("Thong tin sinh vien:")
                print(sv)
                return
        print("Khong tim thay sinh vien :(((")
    def delete(self):
        try:
            msv=int(input("Nhap ma sinh vien: "))
        except:
            print("Du lieu khong hop le!!")
            return
        for sv in self.liststudent:
            if sv.msv==msv:
                self.liststudent.remove(sv)
                print(f"Xoa sinh vien {msv} thanh cong !")
                return
        print("Khong tim thay sinh vien!")
    def update_point(self):
        try:
            msv=int(input("Nhap ma sinh vien: "))
        except:
            print("Du lieu khong hop le!!")
            return
        for sv in self.liststudent:
            if sv.msv==msv:
                print(f"Diem TDTT hien tai cua sinh vien: {sv.point}")
                try:
                    new_point=float(input("Nhap diem cap nhat: "))
                except:
                    print("Du lieu khong hop le!!!")
                    return
                sv.point=new_point
                print("Diem da duoc cap nhat!!")
                return
        print("Khong tim thay sinh vien!")
def main():
    manage=manageStudent()
    while(1):
        print("------------StudentHuBByGemini-------------")
        print("|                                         |")
        print("|         1.Them Sinh Vien                |")
        print("|         2.Tim Sinh Vien                 |")
        print("|         3.Xoa Sinh Vien                 |")
        print("|         4.Hien thi toan bo Sinh Vien    |")
        print("|         5.Cap nhat diem                 |")
        print("|         0.Thoat chuong trinh            |")
        print("|                                         |")
        print("-------------------------------------------\n")
        try:
            choice=int(input("Vui long nhap thao tac: "))
        except:
            choice=int(input("Du lieu khong hop le vui long nhap lai"))
            continue
        if not 0<=choice<=5:
            print("Du lieu khong hop le vui long nhap lai")
            continue
        if choice==1: manage.add()
        elif choice==2: manage.findid()
        elif choice==3: manage.delete()
        elif choice==4: manage.hienthi()
        elif choice==5: manage.update_point()
        else: 
            print("Da thoat chuong trinh!!")
            break
    return

if __name__== "__main__":
    main()

        
