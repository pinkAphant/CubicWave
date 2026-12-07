"""dining_table_round_oak_4seat: 1120x1120x750 round 4-seat oak pedestal table.

Four splayed curved-bevel oak pedestal feet (z=0..110, oak #A57848) meeting a
10-facet turned central column (d=170..130, z=110..712) supporting an 18-facet
round chamfered oak top (d=1120, h=38 at z=712..750).
"""
import sand3d as s3d

W, D, H = 1120, 1120, 750
OAK = ("oak", "#A57848")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "table_body",
    "mass_kg": {"table_body": 38.0},
    "root_extras": {"propRole": "dining_table", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # four splayed curved-bevel pedestal feet, floor z=0, overlapping the hub
    foot_1 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("foot_1", 520, 130, 80), x=300, z=0), 6, "top"), *OAK)
    foot_2 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("foot_2", 130, 520, 72), y=300, z=0), 6, "top"), *OAK)
    foot_3 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("foot_3", 520, 130, 80), x=-300, z=0), 6, "top"), *OAK)
    foot_4 = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("foot_4", 130, 520, 72), y=-300, z=0), 6, "top"), *OAK)
    # fuse the crossing feet into one solid (removes internal coplanar faces)
    foot_1 = s3d.join(foot_1, foot_2, foot_3, foot_4)

    # center hub the feet splay from
    with s3d.facets(10):
        hub = s3d.material(
            s3d.at(s3d.cylinder("foot_hub", 240, 150), z=2), *OAK)

    # sturdy 10-facet turned central column d=170..130, z=110..712
    with s3d.facets(10):
        column = s3d.loft(
            "column",
            s3d.at(s3d.circle(170), z=110),
            s3d.at(s3d.circle(150), z=280),
            s3d.at(s3d.circle(130), z=520),
            s3d.at(s3d.circle(150), z=680),
        )
    column = s3d.material(column, *OAK)

    # column cap just under the top
    with s3d.facets(10):
        cap = s3d.material(
            s3d.at(s3d.cylinder("column_cap", 220, 32), z=680), *OAK)

    # crisp 18-facet round chamfered oak top d=1120, h=38 at z=712..750
    with s3d.facets(18):
        top = s3d.at(s3d.cylinder("table_top", 1120, 38), z=712)
    top = s3d.chamfer(top, 12, "top")
    top = s3d.material(top, *OAK)

    return s3d.assembly("dining_table_round_oak_4seat", foot_1, hub, column, cap,
                        top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_table_round_oak_4seat.glb")
