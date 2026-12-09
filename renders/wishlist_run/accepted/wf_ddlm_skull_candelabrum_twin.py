"""Twin-candle skull candelabrum with curved brass arms and glowing flames."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EDE5D5")
BRASS = ("brass", "#D6A84A")
FLAME = ("light", "#FFAA33")

WIDTH = 360
DEPTH = 220
HEIGHT = 380


def build():
    parts = []
    with s3d.facets(12):
        # Stepped ceramic calavera base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("skull_base", 180, 24), *CERAMIC), z=0)
        cranium = s3d.at(s3d.material(s3d.sphere("skull_cranium", 150), *CERAMIC), z=24)
        jaw = s3d.at(s3d.material(s3d.box("skull_jaw", 96, 72, 48), *CERAMIC), y=-48, z=48)
        parts.extend([base, cranium, jaw])

        # Twin curved brass arms rising from jaw to z=320
        for side, sx in [("left", -1), ("right", 1)]:
            arm = s3d.wire(
                f"brass_arm_{side}",
                [(sx * 36, -48, 72), (sx * 110, -48, 140), (sx * 150, -48, 240), (sx * 150, -48, 320)],
                16,
            )
            parts.append(s3d.material(arm, *BRASS))

            with s3d.facets(8):
                cup = s3d.at(s3d.material(s3d.cylinder(f"candle_cup_{side}", 44, 16), *BRASS), x=sx * 150, z=316)
                candle = s3d.at(s3d.material(s3d.cylinder(f"candle_taper_{side}", 24, 40), *CERAMIC), x=sx * 150, z=328)
                flame = s3d.at(s3d.material(s3d.cone(f"candle_flame_{side}", 20, 24, d2=4), *FLAME), x=sx * 150, z=356)
                parts.extend([cup, candle, flame])

    return s3d.assembly("wf_ddlm_skull_candelabrum_twin", *parts)
