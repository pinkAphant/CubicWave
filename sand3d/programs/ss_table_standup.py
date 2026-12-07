"""ss_table_standup: 700 x 700 x 1100 faceted stand-up table, 28 kg dynamic prop.

Chalk octagon top polygon(8, 700) x 50 (z 1050..1100, 8 mm top chamfer) on a
slate octagon pedestal polygon(8, 160) x 1000 (z 50..1050) over an orange
octagon base polygon(8, 500) x 50 (z 0..50). Three stacked flush bands, no
cuts, no cylinders.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "standup_pedestal",
    "mass_kg": {"standup_pedestal": 28.0},
    "root_extras": {"propRole": "table_standup", "socketType": "prop", "contactDots": []},
}


def build():
    top = s3d.material(
        s3d.chamfer(
            s3d.at(s3d.extrude("standup_top", s3d.polygon(8, 700), 50), z=1050),
            8, "top"),
        *CHALK, roughness=0.9)
    pedestal = s3d.material(
        s3d.at(s3d.extrude("standup_pedestal", s3d.polygon(8, 160), 1000), z=50),
        *SLATE)
    base = s3d.material(
        s3d.at(s3d.extrude("standup_base", s3d.polygon(8, 500), 50), z=0),
        *ORANGE)

    return s3d.assembly("ss_table_standup", top, pedestal, base)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_table_standup_0.7x0.7x1.1.glb")
