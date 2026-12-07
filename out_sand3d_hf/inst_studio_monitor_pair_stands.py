"""Matched stereo pair of studio reference monitors on tall triangular-base floor stands."""
import math
import sand3d as s3d

STEEL = ("steel", "#26292E")
CAB_BLACK = ("painted_metal", "#212429")
CONE_WHITE = ("ceramic", "#ECEAE3")
TWEETER_BLACK = ("rubber", "#16181B")

W, D, H = 960, 340, 1180


def build():
    parts = []
    # Floor cable-bridge tie bar at z=4..16 (offset 4 mm from z=0 and z=20 of bases to avoid coplanar Z-fighting)
    bridge_bar = s3d.at(s3d.material(s3d.box("floor_cable_bridge", 710, 28, 12), *STEEL), x=0, y=135, z=4)
    parts.append(bridge_bar)

    for side, cx, toe in (("left", -355, -10), ("right", 355, 10)):
        tri_pts = [(0, -168), (125, 168), (-125, 168)]
        base_plate = s3d.extrude(f"stand_tri_base_{side}", s3d.poly(tri_pts, chamfer=12), 20)
        base_plate = s3d.at(s3d.material(base_plate, *STEEL), x=cx, y=0, z=0, rz=toe)
        parts.append(base_plate)

        with s3d.facets(10):
            col = s3d.at(
                s3d.material(s3d.cylinder(f"stand_column_{side}", 44, 834), *STEEL),
                x=cx, y=0, z=18,
            )
            parts.append(col)

        top_plate = s3d.at(
            s3d.material(s3d.box(f"stand_top_plate_{side}", 210, 240, 20), *STEEL),
            x=cx, y=0, z=850, rz=toe,
        )
        parts.append(top_plate)

        cab_raw = s3d.box(f"monitor_cabinet_{side}", 210, 250, 310)
        recess = s3d.at(s3d.box(f"baffle_cut_{side}", 176, 18, 276), x=0, y=-120, z=17)
        cab = s3d.cut(cab_raw, recess)
        cab = s3d.at(s3d.material(cab, *CAB_BLACK), x=cx, y=0, z=870, rz=toe)
        parts.append(cab)

        rad = math.radians(toe)
        cos_t, sin_t = math.cos(rad), math.sin(rad)

        def place_local(ly, lz):
            gx = cx + round(-ly * sin_t)
            gy = round(ly * cos_t)
            return gx, gy, 870 + lz

        with s3d.facets(12):
            wx, wy, wz = place_local(-108, 118)
            woofer = s3d.at(
                s3d.material(s3d.cylinder(f"woofer_cone_{side}", 144, 16), *CONE_WHITE),
                x=wx, y=wy, z=wz, rx=90, rz=toe,
            )
            dx, dy, dz = place_local(-118, 118)
            dustcap = s3d.at(
                s3d.material(s3d.cylinder(f"woofer_dustcap_{side}", 46, 14), *TWEETER_BLACK),
                x=dx, y=dy, z=dz, rx=90, rz=toe,
            )
            tx, ty, tz = place_local(-108, 236)
            tweeter = s3d.at(
                s3d.material(s3d.cylinder(f"tweeter_dome_{side}", 54, 16), *TWEETER_BLACK),
                x=tx, y=ty, z=tz, rx=90, rz=toe,
            )
            parts.extend([woofer, dustcap, tweeter])

    return s3d.assembly("inst_studio_monitor_pair_stands", *parts)
