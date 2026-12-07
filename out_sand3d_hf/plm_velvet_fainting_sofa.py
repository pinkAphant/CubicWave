"""Deep plum velvet fainting sofa with carved walnut legs, asymmetrical backrest, and rolled bolster."""
import sand3d as s3d

PLUM_VELVET = ("velvet", "#5B214A")
PLUM_TRIM = ("velvet", "#7A3466")
WALNUT = ("walnut", "#4A2C22")
BRASS = ("brass", "#CFA44E")

SEAT_W = 1620
SEAT_D = 720
LEG_H = 190
RAIL_H = 90
CUSHION_H = 130


def build():
    parts = []
    # Four turned walnut legs with brass ferrules
    with s3d.facets(10):
        for i, (lx, ly) in enumerate([
            (-SEAT_W // 2 + 70, -SEAT_D // 2 + 65),
            (SEAT_W // 2 - 70, -SEAT_D // 2 + 65),
            (-SEAT_W // 2 + 70, SEAT_D // 2 - 65),
            (SEAT_W // 2 - 70, SEAT_D // 2 - 65),
        ]):
            ferrule = s3d.at(s3d.material(s3d.cylinder(f"leg_ferrule_{i}", 36, 40), *BRASS), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cone(f"walnut_leg_{i}", 38, LEG_H - 40, d2=62), *WALNUT), x=lx, y=ly, z=40)
            parts.extend([ferrule, leg])

    # Walnut base rail frame
    base_rail = s3d.at(s3d.material(s3d.box("sofa_base_rail", SEAT_W, SEAT_D, RAIL_H), *WALNUT), z=LEG_H)
    parts.append(base_rail)

    seat_z = LEG_H + RAIL_H  # 280
    # Main velvet seat cushion + 3 quilted cushion pads
    seat_deck = s3d.at(s3d.material(s3d.box("seat_cushion_deck", SEAT_W - 24, SEAT_D - 24, CUSHION_H), *PLUM_VELVET), z=seat_z)
    parts.append(seat_deck)

    # Asymmetrical sweeping backrest along +Y, higher on the -X head end
    back_z = seat_z + CUSHION_H  # 410
    back_left = s3d.at(
        s3d.material(s3d.box("backrest_head_wing", 820, 120, 360), *PLUM_VELVET),
        x=-SEAT_W // 2 + 420, y=SEAT_D // 2 - 72, z=back_z
    )
    back_slope = s3d.at(
        s3d.material(s3d.wedge("backrest_taper_wing", 540, 112, 340, top=140), *PLUM_VELVET),
        x=290, y=SEAT_D // 2 - 72, z=back_z
    )
    # Left scrolled armrest on -X (stops before backrest_head_wing, 310mm tall)
    arm_wall = s3d.at(
        s3d.material(s3d.box("left_armrest_wall", 130, SEAT_D - 144, 310), *PLUM_VELVET),
        x=-SEAT_W // 2 + 77, y=-60, z=back_z
    )
    parts.extend([back_left, back_slope, arm_wall])

    # Rolled bolster pillow at the -X head end + brass studs along base rail
    with s3d.facets(12):
        bolster = s3d.at(
            s3d.at(s3d.material(s3d.cylinder("velvet_bolster", 180, SEAT_D - 220), *PLUM_TRIM), rx=90),
            x=-SEAT_W // 2 + 240, y=-40, z=back_z - 10
        )
        parts.append(bolster)

        for idx, sx in enumerate(range(-650, 700, 130)):
            stud = s3d.at(
                s3d.at(s3d.material(s3d.cylinder(f"brass_stud_{idx}", 16, 14), *BRASS), rx=90),
                x=sx, y=-SEAT_D // 2 + 2, z=LEG_H + RAIL_H // 2 - 8
            )
            parts.append(stud)

    return s3d.assembly("plm_velvet_fainting_sofa", *parts)
