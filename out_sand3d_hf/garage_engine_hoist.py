"""Red 2-ton folding hydraulic shop engine hoist cherry-picker with boom_lift_hinge."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#C92A24")
STEEL_DARK = ("painted_metal", "#34383E")
CHROME = ("chrome", "#C8D0D6")


def build():
    parts = []
    # 6 dark steel swivel casters (d=90, seated at z=0..90)
    with s3d.facets(8):
        caster_xy = [
            (-320, 760), (320, 760),
            (-368, 260), (368, 260),
            (-485, -768), (485, -768),
        ]
        for idx, (cx, cy) in enumerate(caster_xy, 1):
            c = s3d.material(s3d.cylinder(f"caster_{idx}", 90, 36), *STEEL_DARK)
            parts.append(s3d.at(c, x=cx, y=cy, z=45, rx=90))

    # Rear crossbeam, center spine, and splayed outrigger legs (z=86..166, y=-835..+845 = 1680 mm)
    parts.append(s3d.at(s3d.material(s3d.box("rear_crossbeam", 740, 90, 80), *CRIMSON), y=760, z=86))
    parts.append(s3d.at(s3d.material(s3d.box("center_spine", 100, 620, 80), *CRIMSON), y=520, z=86))
    parts.append(s3d.at(s3d.material(s3d.box("outrigger_left", 80, 1556, 80), *CRIMSON), x=-400, y=-19, z=86, rz=-6))
    parts.append(s3d.at(s3d.material(s3d.box("outrigger_right", 80, 1556, 80), *CRIMSON), x=400, y=-19, z=86, rz=6))

    # Upright mast post (y=680, z=166..1446) + diagonal gusset braces
    mast = s3d.at(s3d.material(s3d.box("mast_post", 96, 96, 1280), *CRIMSON), y=680, z=166)
    parts.append(mast)
    parts.append(s3d.at(s3d.material(s3d.box("gusset_brace", 72, 72, 620), *CRIMSON), y=500, z=160, rx=-34))

    # Hydraulic ram piston + chrome rod + manual pump lever
    with s3d.facets(8):
        ram_cyl = s3d.material(s3d.cylinder("hydraulic_cylinder", 68, 600), *CRIMSON)
        ram_rod = s3d.material(s3d.cylinder("hydraulic_rod", 42, 640), *CHROME)
        pump_lever = s3d.material(s3d.cylinder("pump_lever", 20, 400), *STEEL_DARK)
        parts.append(s3d.at(ram_cyl, y=540, z=480, rx=-28))
        parts.append(s3d.at(ram_rod, y=420, z=780, rx=-28))
        parts.append(s3d.at(pump_lever, x=48, y=685, z=720, rx=22))

    # Inclined telescoping boom arm (w=84 so no coplanar X with mast w=96) + chain links + hook on `boom_lift_hinge`
    boom_main = s3d.at(s3d.material(s3d.box("boom_arm_main", 84, 1200, 96), *CRIMSON), y=120, z=1400, rx=-8)
    boom_ext = s3d.at(s3d.material(s3d.box("boom_arm_ext", 68, 480, 72), *STEEL_DARK), y=-540, z=1534, rx=-8)
    chain_1 = s3d.at(s3d.material(s3d.box("chain_link_1", 26, 26, 80), *STEEL_DARK), y=-730, z=1500)
    chain_2 = s3d.at(s3d.material(s3d.box("chain_link_2", 20, 20, 80), *STEEL_DARK), y=-730, z=1430)
    hook = s3d.at(s3d.material(s3d.box("engine_hook", 64, 30, 90), *STEEL_DARK), y=-730, z=1350)

    boom_group = s3d.group("boom_assembly", boom_main, boom_ext, chain_1, chain_2, hook)
    parts.append(s3d.joint("boom_lift_hinge", boom_group, on=s3d.bbox(mast, "+Z"), kind="revolute", axis="X", range=(-15, 45)))

    return s3d.assembly("garage_engine_hoist", *parts)
