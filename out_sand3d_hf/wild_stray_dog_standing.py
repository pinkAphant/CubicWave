"""Scrappy blunt-faceted medium stray mutt dog standing alert at z=0."""
import sand3d as s3d

TAN = ("leather", "#B8844E")
CREAM = ("fabric", "#EDE6D6")
COLLAR = ("plastic", "#C9342C")
NOSE = ("rubber", "#1C1E22")
EYE = ("glossy_plastic", "#141618")


def build():
    parts = []
    # Four tapered blocky tan-leather legs with paw blocks planted at z=0 (320 mm wide)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 260), *TAN),
                    x=sx * 122,
                    y=sy * 210,
                    z=20,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"paw_{sx}_{sy}", 74, 102, 44), *TAN),
                    x=sx * 122,
                    y=sy * 210 - 14,
                    z=0,
                )
            )

    # Deep chest & tucked waist torso + cream fabric belly
    torso = s3d.at(s3d.material(s3d.box("dog_torso", 240, 520, 210), *TAN), y=0, z=240)
    belly = s3d.at(s3d.material(s3d.box("cream_belly", 170, 440, 50), *CREAM), y=0, z=226)
    parts.extend([torso, belly])

    # Neck + red plastic collar strip
    neck = s3d.at(s3d.material(s3d.box("dog_neck", 130, 130, 140), *TAN), y=-210, z=380, rx=22)
    collar = s3d.at(s3d.material(s3d.box("red_collar", 146, 146, 36), *COLLAR), y=-230, z=430, rx=22)
    parts.extend([neck, collar])

    # Head, wedge snout, black rubber nose, glossy eyes, 1 perked ear + 1 flopped ear
    head = s3d.at(s3d.material(s3d.box("dog_head", 168, 170, 140), *TAN), y=-280, z=450)
    snout = s3d.at(s3d.material(s3d.box("wedge_snout", 96, 110, 74), *TAN), y=-390, z=460)
    nose = s3d.at(s3d.material(s3d.box("black_nose", 40, 30, 28), *NOSE), y=-435, z=512)
    parts.extend([head, snout, nose])

    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 18, 16, 18), *EYE), x=sx * 46, y=-365, z=540))

    ear_perked = s3d.at(s3d.material(s3d.wedge("ear_perked", 28, 56, 70, top=6), *TAN), x=-64, y=-260, z=550)
    ear_flopped = s3d.at(s3d.material(s3d.box("ear_flopped", 28, 58, 84), *TAN), x=88, y=-260, z=490, ry=25)
    parts.extend([ear_perked, ear_flopped])

    # Curved upright tail anchored into torso rear (y=240..430 -> total Y = 880 mm)
    tail = s3d.at(s3d.material(s3d.box("upright_tail", 44, 260, 44), *TAN), y=296, z=360, rx=-35)
    parts.append(tail)

    return s3d.assembly("wild_stray_dog_standing", *parts)
