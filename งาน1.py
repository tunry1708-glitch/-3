import math

def show_menu():
    while True:
        print("เมนูการทำงาน:")
        print("กด 1: หาพื้นที่สี่เหลี่ยม (Rectangle Area)")
        print("กด 2: หาพื้นที่สามเหลี่ยม (Triangle Area)")
        print("กด 3: หาพื้นที่วงกลม (Circle Area)")
        print("กด 4: หาพื้นที่สี่เหลี่ยมจัตุรัส (Square Area)")
        print("กด 5: สี่เหลี่ยมผืนผ้า (Rectangle Area)")
        print("กด 6: สี่เหลี่ยมด้านขนาน (Parallelogram Area)")
        print("กด 7: สี่เหลี่ยมขนมเปียกปูน (Rhombus Area)")
        print("กด 8: วงรี (Ellipse Area)")
        print("กด 9: ครึ่งวงกลม (Semicircle Area)")
        print("กด 10: รูปว่าว (Kite Area)")
        print("กด 11: ห้าเหลี่ยมด้านเท่า (Pentagon Area)")
        print("กด 12: หกเหลี่ยมด้านเท่า (Hexagon Area)")
        print("กด 13: ภาคของวงกลม (Sector Area)")
        print("กด 14: วงแหวน (Annulus Area)")
        print("กด 15: แปดเหลี่ยมด้านเท่า (Octagon Area)")
        print("กด 16: เจ็ดเหลี่ยมด้านเท่า (Heptagon Area)")
        print("กด 17: สิบเหลี่ยมด้านเท่า (Decagon Area)")
        print("กด 18: สิบสองเหลี่ยมด้านเท่า (Dodecagon Area)")
        print("กด 0: ออกจากโปรแกรม (Exit)")


        choice = input("โปรดเลือกหมายเลขเมนู: ")

        if choice == '1':
                print("คุณเลือกหาพื้นที่สี่เหลี่ยม")
                rectangle_area()
        elif choice == '2':
                print("คุณเลือกหาพื้นที่สามเหลี่ยม")
                triangle_area()
        elif choice == '3':
                print("คุณเลือกหาพื้นที่วงกลม")
                circle_area()
        elif choice == '4':
                print("คุณเลือกหาพื้นที่สี่เหลี่ยมจัตุรัส")
                square_area()
        
        elif choice == '5':
                print("คุณเลือกหาพื้นที่สี่เหลี่ยมคางหมู")
                trapezoid_area()

        elif choice == '6':
            parallelogram_area()

        elif choice == '7':
            rhombus_area()

        elif choice == '8':
            ellipse_area()

        elif choice == '9':
            semicircle_area()

        elif choice == '10':
            kite_area()

        elif choice == '11':
            pentagon_area()

        elif choice == '12':
            hexagon_area()

        elif choice == '13':
            sector_area()

        elif choice == '14':
            annulus_area()

        elif choice == '15':
            octagon_area()

        elif choice == '16':
            heptagon_area()

        elif choice == '17':
            decagon_area()

        elif choice == '18':
            dodecagon_area()

        elif choice == '0':
            print("\nขอบคุณที่มาลองใช้โปรแกรม!")
            break
        
        else:
                print("\nโปรดเลือกหมายเลขเมนูที่ถูกต้อง\n")
                continue

        again = input("\nต้องการคำนวณต่อหรือไม่? (y/n): ").strip().lower()
        if again != 'y':
            print("\nขอบคุณที่มาลองใช้โปรแกรม!")
            break

def rectangle_area():
        length = float(input("ป้อนความยาว: "))
        width = float(input("ป้อนความกว้าง: "))
        area = length * width
        print("พื้นที่สี่เหลี่ยมผืนผ้าคือ:", area)

def triangle_area():
        base = float(input("ป้อนความยาวฐาน: "))
        height = float(input("ป้อนความสูง: "))
        area = 0.5 * base * height
        print("พื้นที่สามเหลี่ยมคือ:", area)

def circle_area():
        radius = float(input("ป้อนรัศมี: "))
        area = math.pi * radius ** 2
        print("พื้นที่วงกลมคือ:", area)

def square_area():
        side = float(input("ป้อนความยาวด้าน: "))
        area = side * side
        print("พื้นที่สี่เหลี่ยมจัตุรัสคือ:", area)


def trapezoid_area():
        base1 = float(input("ป้อนความยาวฐานบน: "))
        base2 = float(input("ป้อนความยาวฐานล่าง: "))
        height = float(input("ป้อนความสูง: "))
        area = 0.5 * (base1 + base2) * height
        print("พื้นที่สี่เหลี่ยมคางหมูคือ:", area)


def parallelogram_area():
        base = float(input("ป้อนความยาวฐาน: "))
        height = float(input("ป้อนความสูง: "))
        area = base * height
        print("พื้นที่สี่เหลี่ยมด้านขนานคือ:", area)


def rhombus_area():
        d1 = float(input("ป้อนเส้นทแยงมุมที่ 1: "))
        d2 = float(input("ป้อนเส้นทแยงมุมที่ 2: "))
        area = 0.5 * d1 * d2
        print("พื้นที่สี่เหลี่ยมขนมเปียกปูนคือ:", area)


def ellipse_area():
        a = float(input("ป้อนกึ่งแกนยาว: "))
        b = float(input("ป้อนกึ่งแกนสั้น: "))
        area = math.pi * a * b
        print("พื้นที่วงรีคือ:", area)


def semicircle_area():
        radius = float(input("ป้อนรัศมี: "))
        area = 0.5 * math.pi * radius ** 2
        print("พื้นที่ครึ่งวงกลมคือ:", area)


def kite_area():
        d1 = float(input("ป้อนเส้นทแยงมุมที่ 1: "))
        d2 = float(input("ป้อนเส้นทแยงมุมที่ 2: "))
        area = 0.5 * d1 * d2
        print("พื้นที่รูปว่าวคือ:", area)


def pentagon_area():
        side = float(input("ป้อนความยาวด้าน: "))
        apothem = float(input("ป้อนความยาวอปอเธม: "))
        area = 0.5 * (5 * side) * apothem
        print("พื้นที่ห้าเหลี่ยมด้านเท่าคือ:", area)


def hexagon_area():
        side = float(input("ป้อนความยาวด้าน: "))
        apothem = float(input("ป้อนความยาวอปอเธม: "))
        area = 0.5 * (6 * side) * apothem
        print("พื้นที่หกเหลี่ยมด้านเท่าคือ:", area)

def sector_area():
    radius = float(input("ป้อนรัศมี: "))
    angle = float(input("ป้อนมุมองศา: "))
    area = (angle / 360) * math.pi * radius ** 2
    print("พื้นที่ภาคของวงกลมคือ:", area)


def annulus_area():
    outer = float(input("ป้อนรัศมีวงกลมใหญ่: "))
    inner = float(input("ป้อนรัศมีวงกลมเล็ก: "))
    area = math.pi * (outer ** 2 - inner ** 2)
    print("พื้นที่วงแหวนคือ:", area)


def octagon_area():
    side = float(input("ป้อนความยาวด้าน: "))
    apothem = float(input("ป้อนความยาวอปอเธม: "))
    area = 0.5 * (8 * side) * apothem
    print("พื้นที่แปดเหลี่ยมด้านเท่าคือ:", area)

def heptagon_area():
    side = float(input("ป้อนความยาวด้าน: "))
    apothem = float(input("ป้อนความยาวอปอเธม: "))
    area = 0.5 * (7 * side) * apothem
    print("พื้นที่เจ็ดเหลี่ยมด้านเท่าคือ:", area)

def decagon_area():
    side = float(input("ป้อนความยาวด้าน: "))
    apothem = float(input("ป้อนความยาวอปอเธม: "))
    area = 0.5 * (10 * side) * apothem
    print("พื้นที่สิบเหลี่ยมด้านเท่าคือ:", area)

def dodecagon_area():
    side = float(input("ป้อนความยาวด้าน: "))
    apothem = float(input("ป้อนความยาวอปอเธม: "))
    area = 0.5 * (12 * side) * apothem
    print("พื้นที่สิบสองเหลี่ยมด้านเท่าคือ:", area)

show_menu()