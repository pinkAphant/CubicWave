"""ss_locker — 2 m crew gear cabinet, 600 x 500 x 2000 mm, hinged leaf.

Chalk cabinet body (y -210..250) with recessed front panel seams, three vent
slots and an orange top stripe inset in the band above the leaf, teal name
plate inset below it. The leaf (chalk panel with a recessed slate handle,
grouped) swings 0..100 deg outward toward -Y on locker_hinge, pivoting at the
body's front-right-bottom corner (x=+300, y=-210, z=0).
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "mass_kg": {"locker_hinge": 14.0},
    "no_collider": ["stripe_band", "name_plate"],
}


def build():
    # chalk cabinet body with recessed front detailing
    body = s3d.material(s3d.at(s3d.box("cabinet_body", 600, 460, 2000), y=20),
                        *CHALK, roughness=0.9)
    tools = []
    for x in (-150, 150):                        # vertical front panel seams
        tools.append(s3d.at(s3d.box(f"seam_{'r' if x > 0 else 'l'}", 8, 12, 1500),
                            x=x, y=-206, z=250))
    for x in (-180, 0, 180):                     # three vent slots near the top
        tools.append(s3d.at(s3d.box(f"vent_{x}", 140, 48, 22), x=x, y=-188, z=1946))
    tools.append(s3d.at(s3d.box("stripe_pocket", 596, 12, 18), y=-206, z=1972))
    tools.append(s3d.at(s3d.box("plate_pocket", 308, 12, 30), y=-206, z=6))
    body = s3d.cut(body, *tools)

    # inset bands: orange top stripe above the leaf, teal name plate below it
    stripe = s3d.material(
        s3d.at(s3d.box("stripe_band", 588, 4, 14), y=-206, z=1974), *ORANGE)
    plate = s3d.material(
        s3d.at(s3d.box("name_plate", 300, 4, 24), y=-206, z=9), *TEAL)

    # hinged leaf: chalk panel (recessed handle pocket) + slate handle, grouped
    panel = s3d.material(
        s3d.at(s3d.box("locker_leaf_panel", 600, 40, 1900), y=-230, z=40),
        *CHALK, roughness=0.9)
    panel = s3d.cut(panel,
                    s3d.at(s3d.box("handle_pocket", 44, 26, 164), x=-240, y=-239, z=918))
    handle = s3d.material(
        s3d.at(s3d.box("locker_leaf_handle", 40, 20, 160), x=-240, y=-238, z=920), *SLATE)
    leaf = s3d.group("locker_leaf", panel, handle)

    s3d.joint("locker_hinge", leaf, on=s3d.bbox(body, "+X-Y-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    return s3d.assembly("ss_locker", body, stripe, plate, leaf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_locker_2m.glb")
