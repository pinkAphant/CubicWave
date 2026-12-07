"""Classic triple-head coin gumball and capsule candy vending stand seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
CHROME = ("chrome", "#D4DCE0")
RED = ("painted_metal", "#D42F28")
GLASS = ("glass", "#E4F2F6")
CANDY = ["#E63946", "#F4B942", "#2A9D8F", "#3B82C4", "#9B5DE5"]


def build():
    # Heavy circular base plate (d=340, h=30) + center column + crossbar
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("base_plate", 340, 30), *BLACK), z=0)
    with s3d.facets(10):
        col = s3d.at(s3d.material(s3d.cylinder("center_column", 56, 720), *CHROME), z=30)

    crossbar = s3d.at(s3d.material(s3d.box("head_crossbar", 440, 60, 40), *CHROME), z=740)
    parts = [base, col, crossbar]

    # 3 side-by-side coin-mechanism housings + knobs + glass globes + gumball clusters
    for i, hx in enumerate((-195, 0, 195)):
        housing = s3d.at(
            s3d.material(s3d.box(f"coin_housing_{i}", 150, 150, 210), *RED),
            x=hx,
            z=780,
        )
        with s3d.facets(8):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"coin_knob_{i}", 42, 20), *CHROME),
                x=hx,
                y=-75,
                z=885,
                rx=90,
            )
        with s3d.facets(10):
            globe = s3d.at(
                s3d.material(s3d.cylinder(f"candy_globe_{i}", 148, 270), *GLASS),
                x=hx,
                z=990,
            )
        with s3d.facets(6):
            candy = s3d.at(
                s3d.material(s3d.cylinder(f"gumball_cluster_{i}", 120, 194), "glossy_plastic", CANDY[i]),
                x=hx,
                z=986,
            )
        parts.extend([housing, knob, globe, candy])

    return s3d.assembly("bodega_gumball_triple_stand", *parts)
