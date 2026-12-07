"""facade_bodega_3x3 — 3000 x 400 x 3000 brick corner Bodega storefront with BODEGA sign."""
import sand3d as s3d

W, D, H = 3000, 200, 3000
BRICK = ("concrete", "#9a4b3a")
TRIM = ("painted_metal", "#2c343d")
SIGN_BG = ("plastic", "#f4efe6")
SIGN_FG = ("plastic", "#c92a2a")
GLASS = ("glass", "#7dd3fc")
INTERIOR = ("concrete", "#1e2228")

PIECE_META = {
    "no_collider": ["sign_text"],
}


def build():
    # Outer brick piers, sill, lintel, and parapet cornice (interior face at Y=+100, front at Y=-100)
    pier_l = s3d.at(s3d.box("pier_l", 340, D, H), x=-1330, y=0, z=0)
    pier_r = s3d.at(s3d.box("pier_r", 340, D, H), x=1330, y=0, z=0)
    pier_c = s3d.at(s3d.box("pier_mid", 180, D - 40, 2000), x=-300, y=10, z=250)
    apron = s3d.at(s3d.box("apron", 2320, D - 20, 260), x=0, y=10, z=0)
    over = s3d.at(s3d.box("over_brick", 2320, D, 760), x=0, y=0, z=2240)
    brick = s3d.material(s3d.join(pier_l, pier_r, pier_c, apron, over), *BRICK)

    # Dark steel storefront mullions + cornice trim + recessed interior backing
    cornice = s3d.at(s3d.box("cornice", W, 240, 90), x=0, y=-20, z=2910)
    frame_top = s3d.at(s3d.box("frame_top", 2320, 220, 90), x=0, y=-10, z=2150)
    door_frame = s3d.at(s3d.box("door_mullion", 80, 120, 1900), x=1060, y=-20, z=260)
    trim = s3d.material(s3d.join(cornice, frame_top, door_frame), *TRIM)

    backing = s3d.material(s3d.at(s3d.box("interior_back", 2320, 40, 1900), x=0, y=80, z=260), *INTERIOR)
    glass_l = s3d.material(s3d.at(s3d.box("window_glass_l", 760, 20, 1880), x=-770, y=-20, z=260), *GLASS)
    glass_r = s3d.material(s3d.at(s3d.box("door_glass", 1220, 20, 1880), x=400, y=-20, z=260), *GLASS)

    # Illuminated BODEGA sign box + extruded letters facing -Y (total Y: -200..+100 = 300 mm)
    sign_box = s3d.material(s3d.at(s3d.box("sign_box", 2100, 80, 440), x=0, y=-140, z=2350), *SIGN_BG)
    letters = s3d.extrude("sign_text", s3d.text("BODEGA", 310), 20)
    letters = s3d.at(letters, rx=90)
    letters = s3d.material(s3d.at(letters, x=0, y=-180, z=2415, anchor="-Y-Z"), *SIGN_FG)

    return s3d.assembly("facade_bodega_3x3", brick, trim, backing, glass_l, glass_r, sign_box, letters)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/facade_bodega_3x3.glb")
