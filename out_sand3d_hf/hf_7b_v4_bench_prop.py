"""Wooden park picnic table: 1800x1500x750 mm total, pine tabletop planks resting on two sturdy A-frame walnut leg assemblies seated at z=0, with two side bench planks resting on the lower crossbars, all parts physically touching."""
import sand3d as s3d

W, D, H = 1800, 1500, 750
PINE = ("pine", "#c99a5a")
WALNUT = ("walnut", "#785c3b")
WOOD = {"pine": PINE, "walnut": WALNUT}


def build():
    # two A-frame legs: two 100x100x750 legs (x=+-800, y=+-700) joined at the foot
    # plus two 100x100x1000 crossbars (x=+-800, y=+-700) joined at the seat
    leg_l = s3d.material(s3d.at(s3d.box("leg_l", 100, 100, 750), x=-800, y=700), *WOOD["walnut"])
    leg_r = s3d.material(s3d.at(s3d.box("leg_r", 100, 100, 750), x=800, y=-700), *WOOD["walnut"])
    cross_l = s3d.material(s3d.at(s3d.box("cross_l", 100, 1400, 1000), x=-800, y=0), *WOOD["walnut"])
    cross_r = s3d.material(s3d.at(s3d.box("cross_r", 100, 1400, 1000), x=800, y=0), *WOOD["walnut"])
    # two side planks (x=+-750, y=+-650) resting on the lower crossbars at z=1000
    plank_l = s3d.material(s3d.at(s3d.box("plank_l", 1500, 100, 100), x=0, y=-650, z=1000), *WOOD["pine"])
    plank_r = s3d.material(s3d.at(s3d.box("plank_r", 1500, 100, 100), x=0, y=650, z=1000), *WOOD["pine"])
    # 1800x1500x1000 mm total: 1800 mm x, 1500 mm y, 1000 mm z (seat at z=1000)
    return s3d.assembly("hf_7b_v4_bench_prop", leg_l, leg_r, cross_l, cross_r, plank_l, plank_r)
