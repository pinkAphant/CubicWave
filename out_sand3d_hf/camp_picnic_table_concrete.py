"""camp_picnic_table_concrete — 1860x1560x760 mm brutalist precast concrete picnic table.

Two chamfered concrete pedestal slab legs (140x1420x685 at x=+-560) carry a thick
chamfered tabletop slab (1860x820x75 at z=685..760) and two flanking bench slabs
(1860x320x65 at z=395..460). Static. Materials: concrete.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9a9a92")

W, D, H = 1860, 1560, 760
LEG_X = 560
TOP_T = 75
BENCH_T = 65
BENCH_Z = 395


def build():
    parts = []
    for sx in (-1, 1):
        leg = s3d.chamfer(s3d.box(f"pedestal_leg_{'l' if sx < 0 else 'r'}", 140, 1420, 685), 10)
        parts.append(s3d.material(s3d.at(leg, x=sx * LEG_X, z=0), *CONCRETE))
    top = s3d.chamfer(s3d.box("tabletop_slab", W, 820, TOP_T), 10)
    parts.append(s3d.material(s3d.at(top, z=685), *CONCRETE))
    for sy in (-1, 1):
        bench = s3d.chamfer(s3d.box(f"bench_slab_{'f' if sy < 0 else 'b'}", W, 320, BENCH_T), 8)
        parts.append(s3d.material(s3d.at(bench, y=sy * 620, z=BENCH_Z), *CONCRETE))
    return s3d.assembly("camp_picnic_table_concrete", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/camp_picnic_table_concrete.glb")
