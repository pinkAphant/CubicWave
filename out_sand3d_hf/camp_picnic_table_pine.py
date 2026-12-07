"""camp_picnic_table_pine — 1820x1520x760 mm A-frame timber park picnic table.

Two crossed pine A-frame leg assemblies at x=+-640 (lofted slanted legs) linked by seat
cleats, top batten rails, steel under-brace straps and bolts; 5-plank chamfered pine
tabletop (z=722..760, 10mm drainage gaps) over two 2-plank pine benches. Static.
Materials: pine, oak, steel.
"""
import sand3d as s3d

PINE = ("pine", "#c89a5e")
OAK = ("oak", "#8a6234")
STEEL = ("steel", "#6e747a")

W = 1820
LEG_X = 640
TOP_Z = 722


def build():
    parts = []
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        # slanted A-frame legs: lofted from wide stance to under the top battens
        for sy in (-1, 1):
            sec_lo = s3d.at(s3d.rect(70, 100), x=sx * LEG_X, y=sy * 640, z=0)
            sec_hi = s3d.at(s3d.rect(70, 100), x=sx * LEG_X, y=sy * 150, z=TOP_Z - 2)
            leg = s3d.loft(f"aframe_leg_{tag}_{'f' if sy < 0 else 'b'}", sec_lo, sec_hi)
            parts.append(s3d.material(leg, *PINE))
        # top batten rail carrying all five tabletop planks
        batten = s3d.box(f"top_batten_{tag}", 90, 740, 30)
        parts.append(s3d.material(s3d.at(batten, x=sx * LEG_X, z=TOP_Z - 30), *OAK))
        # seat cleat under both benches
        cleat = s3d.box(f"seat_cleat_{tag}", 90, 1400, 40)
        parts.append(s3d.material(s3d.at(cleat, x=sx * LEG_X, z=382), *OAK))
        # steel under-brace strap between the splayed legs
        strap = s3d.box(f"steel_strap_{tag}", 40, 900, 14)
        parts.append(s3d.material(s3d.at(strap, x=sx * LEG_X, z=300), *STEEL))
        # bolt heads pinning the strap through the legs
        with s3d.facets(8):
            bolt = s3d.cylinder(f"strap_bolt_{tag}", 26, 110)
            parts.append(s3d.material(
                s3d.at(bolt, x=sx * LEG_X - 55, y=436, z=307, ry=90), *STEEL))
    # tabletop: 5 chamfered planks with 10mm drainage gaps resting on the battens
    for i in range(5):
        plank = s3d.chamfer(s3d.box(f"top_plank_{i}", W, 140, 38), 4)
        parts.append(s3d.material(s3d.at(plank, y=(i - 2) * 150, z=TOP_Z), *PINE))
    # benches: 2 planks each side resting on the seat cleats
    for sy in (-1, 1):
        for j, yc in enumerate((540, 690)):
            bench = s3d.box(f"bench_plank_{'f' if sy < 0 else 'b'}_{j}", W, 140, 38)
            parts.append(s3d.material(s3d.at(bench, y=sy * yc, z=422), *PINE))
    return s3d.assembly("camp_picnic_table_pine", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/camp_picnic_table_pine.glb")
