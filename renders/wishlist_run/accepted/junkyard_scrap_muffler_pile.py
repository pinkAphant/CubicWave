"""Tangled pile of rusted scrap exhaust pipes and perforated muffler canisters."""
import sand3d as s3d

STEEL = ("steel", "#6E4A38")
RUST = ("steel", "#5A3828")
DARK = ("steel", "#3A3E42")


def build():
    parts = []
    with s3d.facets(10):
        # Three criss-crossed bent tailpipes seated at z=0
        for i, (px, py, rz) in enumerate(((-220, -180, 18), (180, 140, -24), (-40, 20, 68))):
            pipe = s3d.at(s3d.material(s3d.tube(f"tailpipe_{i}", 56, 42, 620), *STEEL), x=px, y=py, z=28, rz=rz)
            parts.append(pipe)
            # Perforated muffler canister at end of each pipe
            muffler = s3d.at(s3d.material(s3d.cylinder(f"muffler_can_{i}", 148, 320), *RUST), x=px + 120, y=py + 80, z=74, ry=90, rz=rz)
            parts.append(muffler)

        # Extra loose scrap pipes and canisters filling out the 980x840x380 pile
        for i, (px, py, pz, rz) in enumerate(((-320, 220, 0, -32), (280, -200, 0, 42), (60, -260, 0, -14))):
            loose = s3d.at(s3d.material(s3d.tube(f"loose_pipe_{i}", 52, 38, 480), *DARK), x=px, y=py, z=26, rz=rz)
            parts.append(loose)

        # Central perforated muffler canister
        center_muffler = s3d.at(s3d.material(s3d.cylinder("center_muffler", 164, 360), *RUST), x=-180, y=-40, z=160, ry=90, rz=12)
        parts.append(center_muffler)

    return s3d.assembly("junkyard_scrap_muffler_pile", *parts)
