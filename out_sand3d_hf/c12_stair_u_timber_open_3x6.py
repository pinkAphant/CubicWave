"""Grand open-well timber U-stair, 3000 x 6000 x 3000 mm."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 6000, 3000
FLIGHT_W, WELL_W, LANDING_D = 1200, 400, 1300
OAK = ("oak", "#be8f58")
BIRCH = ("birch", "#f3f0e8")
WALNUT = ("walnut", "#5e3c24")


def build():
    parts = []
    for flight, x, direction in (("lower", -800, 1), ("upper", 800, -1)):
        for i in range(10):
            y = -2850 + i * 300 if direction == 1 else 1385 + i * 170
            top = (i + 1) * 150 if direction == 1 else 1500 + (i + 1) * 150
            going = 300 if direction == 1 else 170
            parts.append(s3d.material(s3d.at(s3d.box(
                f"{flight}_birch_riser_{i + 1:02d}", FLIGHT_W, going, top - 50),
                x=x, y=y, z=0), *BIRCH))
            parts.append(s3d.material(s3d.at(s3d.box(
                f"{flight}_oak_tread_{i + 1:02d}", FLIGHT_W, going, 50),
                x=x, y=y, z=top - 50), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("mid_landing_support", 2800, 1300, 1450), y=650, z=0), *BIRCH))
    parts.append(s3d.material(s3d.at(s3d.box("mid_landing_oak", 2800, 1300, 50), y=650, z=1450), *OAK))


    for tag, x, y, z in (("low_inner", -200, -2900, 0), ("low_outer", -1450, -2900, 0),
                         ("mid_inner", 200, 60, 1500), ("mid_outer", 1450, 60, 1500)):
        parts.append(s3d.material(s3d.at(s3d.box(f"corner_newel_{tag}", 100, 100, 1050), x=x, y=y, z=z + (10 if z == 0 else 0)), *WALNUT))
    with s3d.facets(8):
        for side, x in (("inner", -200), ("outer", -1400)):
            parts.append(s3d.material(s3d.wire(f"lower_sweep_{side}", [(x, -2900, 1050), (x, 60, 2550)], 55), *WALNUT))
            for i in range(10):
                y = -2700 + i * 290
                z = 120 + i * 150
                parts.append(s3d.material(s3d.at(s3d.box(f"lower_spindle_{side}_{i}", 25, 25, 940), x=x, y=y, z=z), *BIRCH))
        for side, x in (("inner", 200), ("outer", 1400)):
            parts.append(s3d.material(s3d.wire(f"upper_sweep_{side}", [(x, 60, 2550), (x, 2972, 2972)], 55), *WALNUT))
            for i in range(10):
                y = 300 + i * 290
                z = 1620 + i * 150
                h = min(940, 3000 - z)
                if h > 10 and i < 9:
                    parts.append(s3d.material(s3d.at(s3d.box(f"upper_spindle_{side}_{i}", 25, 25, h), x=x, y=y, z=z), *BIRCH))
        parts.append(s3d.material(s3d.wire("mid_landing_wrap_rail", [(-1450, 60, 2550), (-1450, 1240, 2550), (1450, 1240, 2550), (1450, 60, 2550)], 55), *WALNUT))
    return s3d.assembly("c12_stair_u_timber_open_3x6", *parts)
