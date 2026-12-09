"""Steel mechanic workbench with oak butcher-block top, bench vise, and pegboard."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
OAK = ("oak", "#A67848")
VISE_BLUE = ("painted_metal", "#2E5896")
PEG = ("painted_metal", "#3A4048")

W, D, H = 1820, 740, 1740


def build():
    parts = []
    # Four square steel legs (60x60) at z=0..820
    for ix, lx in enumerate((-850, 850)):
        for iy, ly in enumerate((-310, 310)):
            leg = s3d.at(
                s3d.material(s3d.box(f"bench_leg_{ix}_{iy}", 60, 60, 820), *STEEL),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

    # Lower steel shelf at z=220..250
    lower_shelf = s3d.at(
        s3d.material(s3d.box("lower_steel_shelf", 1700, 620, 30), *STEEL),
        x=0,
        y=0,
        z=220,
    )
    parts.append(lower_shelf)

    # Oak butcher-block top at z=820..880
    top = s3d.at(
        s3d.material(s3d.box("oak_butcher_top", W, D, 60), *OAK),
        x=0,
        y=0,
        z=820,
    )
    parts.append(top)

    # Upper tool pegboard at z=880..1740 (y=330..360)
    pegboard = s3d.at(
        s3d.material(s3d.box("tool_pegboard", W, 30, H - 880), *PEG),
        x=0,
        y=335,
        z=880,
    )
    parts.append(pegboard)

    # Mounted blue bench vise on front-left of top (z=880..1120)
    vise_base = s3d.at(
        s3d.material(s3d.box("vise_base", 220, 220, 60), *VISE_BLUE),
        x=-680,
        y=-220,
        z=880,
    )
    vise_jaw = s3d.at(
        s3d.material(s3d.box("vise_jaw", 220, 80, 180), *VISE_BLUE),
        x=-680,
        y=-290,
        z=940,
    )
    with s3d.facets(8):
        vise_screw = s3d.at(
            s3d.material(s3d.cylinder("vise_screw", 28, 160), *STEEL),
            x=-680,
            y=-330,
            z=1020,
            rx=90,
        )
    parts.extend([vise_base, vise_jaw, vise_screw])

    return s3d.assembly("bench_pegboard_mechanic_table", *parts)
