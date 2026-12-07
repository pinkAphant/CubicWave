"""salon_barber_pole - 260x320x920 mm wall-mounted illuminated spinning barber pole."""
import sand3d as s3d

W, D, H = 260, 320, 920
CHROME = ("chrome", "#DCE2E8")
GLASS = ("glass", "#E4F2F6")
RED = ("glossy_plastic", "#D42F28")
WHITE = ("glossy_plastic", "#F4F4EE")
BLUE = ("glossy_plastic", "#2255A4")
LIGHT = ("light", "#FFF6DC")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # wall plate: full-height, gives X=260 and Z=0..920 extents
    p.append(_b("wall_plate", 260, 40, 920, CHROME, y=145, z=0))
    # cast bracket arms + center housing
    p.append(_b("bracket_arm_top", 120, 220, 80, CHROME, y=40, z=770))
    p.append(_b("bracket_arm_bottom", 120, 220, 80, CHROME, y=40, z=30))
    housing = _b("bracket_housing", 190, 190, 640, CHROME, y=-55, z=140)
    housing_cav = s3d.at(s3d.cylinder("housing_cav_tool", 150, 660), y=-55, z=130)
    p.append(s3d.cut(housing, housing_cav))

    with s3d.facets(14):
        # bottom fluted hemispherical cap seated at z=0
        p.append(s3d.at(s3d.material(
            s3d.dome("cap_bottom", 200, 110), *CHROME), y=-55, z=0))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("flute_ring_bottom", 200, 40), *CHROME), y=-55, z=110))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("flute_ring_top", 200, 30), *CHROME), y=-55, z=740))
        top_dome = s3d.at(s3d.dome("cap_top", 200, 110), y=-55, z=880, rx=180)
        p.append(s3d.material(top_dome, *CHROME))
    # glowing warm top finial globe
    with s3d.facets(12):
        p.append(s3d.at(s3d.material(
            s3d.sphere("finial_globe", 100), *LIGHT), y=-55, z=820))

    # outer clear protective glass cylinder d=200 h=580 seated on rings
    with s3d.facets(14):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("outer_glass_cylinder", 200, 580), *GLASS,
            opacity=0.25), y=-55, z=160))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("pole_spacer_disc", 144, 10), *CHROME), y=-55, z=152))

    # inner rotating striped cylinder on pole_spin joint
    with s3d.facets(12):
        core = [s3d.at(s3d.material(
            s3d.cylinder("stripe_core_white", 140, 560), *WHITE), y=-55, z=150)]
        for i, col in enumerate([RED, BLUE, RED, BLUE, RED, BLUE]):
            core.append(s3d.at(s3d.material(
                s3d.cylinder(f"stripe_band_{i}", 146, 60), *col),
                x=-33, y=-55, z=170 + i * 88, rz=12))
    spinner = s3d.group("pole_spin_leaf", *core)
    s3d.joint("pole_spin", spinner, on=s3d.bbox(p[3], "-Y+Z"),
              kind="revolute", axis="Z", range=(-360, 360))
    p.append(spinner)
    return s3d.assembly("salon_barber_pole", *p)
