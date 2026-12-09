"""Slanted walnut kitchen knife block holding 6 stainless chef and steak knives."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
CHROME = ("chrome", "#DCE2E8")
PLASTIC = ("plastic", "#1E2024")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "knife_block_body",
    "mass_kg": {"knife_block_body": 2.4},
    "root_extras": {"propRole": "knife_block", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    # Slanted walnut block (140 x 240 x 180)
    block = s3d.at(s3d.material(s3d.box("knife_block_body", 140, 240, 180), *WALNUT), z=0)
    parts.append(block)

    # 6 knife handles seated on top of block (z=180..240)
    with s3d.facets(6):
        for i in range(6):
            hx = -50 + i * 20
            hy = -60 + i * 24
            handle = s3d.at(
                s3d.material(s3d.cylinder(f"knife_handle_{i}", 18, 60), *PLASTIC),
                x=hx,
                y=hy,
                z=180,
            )
            parts.append(handle)

    return s3d.assembly("food_knife_block_wood_6pc", *parts)
