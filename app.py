
from flask import Flask, render_template, request
import math

app = Flask(__name__)


def rectangle_area(length, width):
    return length * width


def triangle_area(base, height):
    return 0.5 * base * height


def circle_area(radius):
    return math.pi * radius ** 2


def square_area(side):
    return side * side


def trapezoid_area(base1, base2, height):
    return 0.5 * (base1 + base2) * height

def parallelogram_area(base, height):
    return base * height


def rhombus_area(diagonal1, diagonal2):
    return 0.5 * diagonal1 * diagonal2

def semicircle_area(radius):
    return 0.5 * math.pi * radius ** 2


def kite_area(diagonal1, diagonal2):
    return 0.5 * diagonal1 * diagonal2


def pentagon_area(side, apothem):
    return 0.5 * (5 * side) * apothem


def hexagon_area(side, apothem):
    return 0.5 * (6 * side) * apothem


def sector_area(radius, angle):
    return (angle / 360) * math.pi * radius ** 2


def annulus_area(outer, inner):
    return math.pi * (outer ** 2 - inner ** 2)


def octagon_area(side, apothem):
    return 0.5 * (8 * side) * apothem


def heptagon_area(side, apothem):
    return 0.5 * (7 * side) * apothem


def decagon_area(side, apothem):
    return 0.5 * (10 * side) * apothem


def dodecagon_area(side, apothem):
    return 0.5 * (12 * side) * apothem

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    shape = request.form.get("shape")

    try:
        if shape == "rectangle":
            length = float(request.form["length"])
            width = float(request.form["width"])

            if not all(math.isfinite(x) and x > 0 for x in [length, width]):
                raise ValueError()

            area = rectangle_area(length, width)
            name = "สี่เหลี่ยมผืนผ้า"

        elif shape == "triangle":
            base = float(request.form["base"])
            height = float(request.form["height"])

            if not all(math.isfinite(x) and x > 0 for x in [base, height]):
                raise ValueError()

            area = triangle_area(base, height)
            name = "สามเหลี่ยม"

        elif shape == "circle":
            radius = float(request.form["radius"])

            if not math.isfinite(radius) or radius <= 0:
                raise ValueError()

            area = circle_area(radius)
            name = "วงกลม"

        elif shape == "square":
            side = float(request.form["side"])

            if not math.isfinite(side) or side <= 0:
                raise ValueError()

            area = square_area(side)
            name = "สี่เหลี่ยมจัตุรัส"

        elif shape == "trapezoid":
            base1 = float(request.form["base1"])
            base2 = float(request.form["base2"])
            height = float(request.form["height"])

            if not all(math.isfinite(x) and x > 0 for x in [base1, base2, height]):
                raise ValueError()

            area = trapezoid_area(base1, base2, height)
            name = "สี่เหลี่ยมคางหมู"

        elif shape == "parallelogram":
            base = float(request.form["base"])
            height = float(request.form["height"])

            if not all(math.isfinite(x) and x > 0 for x in [base, height]):
                raise ValueError()

            area = parallelogram_area(base, height)
            name = "สี่เหลี่ยมด้านขนาน"

        elif shape == "rhombus":
            diagonal1 = float(request.form["diagonal1"])
            diagonal2 = float(request.form["diagonal2"])

            if not all(math.isfinite(x) and x > 0 for x in [diagonal1, diagonal2]):
                raise ValueError()

            area = rhombus_area(diagonal1, diagonal2)
            name = "สี่เหลี่ยมขนมเปียกปูน"

        elif shape == "ellipse":
            a = float(request.form["major"])
            b = float(request.form["minor"])

            if not all(math.isfinite(x) and x > 0 for x in [a, b]):
                raise ValueError()

            area = math.pi * a * b
            name = "วงรี"

        elif shape == "semicircle":
            radius = float(request.form["radius"])

            if not math.isfinite(radius) or radius <= 0:
                raise ValueError()

            area = semicircle_area(radius)
            name = "ครึ่งวงกลม"

        elif shape == "kite":
            diagonal1 = float(request.form["diagonal1"])
            diagonal2 = float(request.form["diagonal2"])

            if not all(math.isfinite(x) and x > 0 for x in [diagonal1, diagonal2]):
                raise ValueError()

            area = kite_area(diagonal1, diagonal2)
            name = "รูปว่าว"

    
        elif shape == "pentagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = pentagon_area(side, apothem)
            name = "ห้าเหลี่ยมด้านเท่า"

        elif shape == "hexagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = hexagon_area(side, apothem)
            name = "หกเหลี่ยมด้านเท่า"

        elif shape == "sector":
            radius = float(request.form["radius"])
            angle = float(request.form["angle"])

            if not math.isfinite(radius) or radius <= 0:
                raise ValueError()

            if not math.isfinite(angle) or angle < 0 or angle > 360:
                raise ValueError()

            area = sector_area(radius, angle)
            name = "ภาคของวงกลม"

        elif shape == "annulus":
            outer = float(request.form["outer"])
            inner = float(request.form["inner"])

            if not all(math.isfinite(x) and x > 0 for x in [outer, inner]):
                raise ValueError()

            if outer <= inner:
                raise ValueError()

            area = annulus_area(outer, inner)
            name = "วงแหวน"

        elif shape == "octagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = octagon_area(side, apothem)
            name = "แปดเหลี่ยมด้านเท่า"

        elif shape == "heptagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = heptagon_area(side, apothem)
            name = "เจ็ดเหลี่ยมด้านเท่า"

        elif shape == "decagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = decagon_area(side, apothem)
            name = "สิบเหลี่ยมด้านเท่า"

        elif shape == "dodecagon":
            side = float(request.form["side"])
            apothem = float(request.form["apothem"])

            if not all(math.isfinite(x) and x > 0 for x in [side, apothem]):
                raise ValueError()

            area = dodecagon_area(side, apothem)
            name = "สิบสองเหลี่ยมด้านเท่า"


        else:
            raise ValueError()

        return render_template(
            "index.html",
            result=area,
            shape_name=name
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="กรุณากรอกตัวเลขให้ถูกต้องและมากกว่า 0"
        )


if __name__ == "__main__":
    app.run(debug=True)