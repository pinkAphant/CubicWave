"""Vintage countertop rambutan gumball dispenser with crimson pedestal, glass globe, candy spheres, and crank lever."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#BA1D3A")
CHROME = ("chrome", "#D8DCE2")
GLASS = ("glass", "#E2F4FA")
BRASS = ("brass", "#D6AA44")
LIME = ("glossy_plastic", "#65D448")
GOLD = ("glossy_plastic", "#F2BE38")


def build():
    parts = []
    with s3d.facets(12):
        # Cast metal pedestal base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("dispenser_base", 220, 40), *CRIMSON), z=0)
        pedestal = s3d.at(s3d.material(s3d.cone("dispenser_pedestal", 190, 150, d2=150), *CRIMSON), z=40)
        collar = s3d.at(s3d.material(s3d.cylinder("chrome_collar", 232, 28), *CHROME), z=190)

        # Chute tray protruding on -Y
        chute = s3d.at(
            s3d.material(s3d.box("candy_chute", 72, 64, 56), *CHROME),
            x=0,
            y=-104,
            z=70,
        )

        # Clear glass globe (hollowed cylinder + cap)
        globe_wall = s3d.at(
            s3d.material(s3d.tube("candy_glass_globe", 220, 204, 190), *GLASS),
            z=218,
        )
        parts.extend([base, pedestal, collar, chute, globe_wall])

        # Colorful gumballs inside the globe (bottom row seated at z=218)
        for idx, (gx, gy, gz, mat) in enumerate([
            (0, 0, 218, CRIMSON),
            (-48, -32, 218, LIME),
            (48, -32, 218, GOLD),
            (-42, 42, 218, GOLD),
            (42, 42, 218, CRIMSON),
            (0, -18, 260, LIME),
            (-36, 20, 260, CRIMSON),
            (36, 20, 260, GOLD),
        ]):
            ball = s3d.at(s3d.material(s3d.sphere(f"gumball_{idx}", 50), *mat), x=gx, y=gy, z=gz)
            parts.append(ball)

        # Crimson spiky lid
        lid_cap = s3d.at(s3d.material(s3d.cylinder("globe_lid_cap", 232, 32), *CRIMSON), z=408)
        lid_finial = s3d.at(s3d.material(s3d.cone("lid_rambutan_spike", 48, 72, d2=14), *BRASS), z=440)
        parts.extend([lid_cap, lid_finial])

    # Rotating brass crank lever on -Y front face
    crank_hub = s3d.at(
        s3d.material(s3d.box("crank_hub", 44, 24, 44), *BRASS),
        x=0,
        y=-100,
        z=140,
    )
    crank_arm = s3d.at(
        s3d.material(s3d.box("crank_arm", 20, 20, 68), *BRASS),
        x=0,
        y=-120,
        z=100,
    )
    crank_grp = s3d.group("dispenser_crank_group", crank_hub, crank_arm)
    s3d.joint(
        "crank_turn",
        crank_grp,
        on=s3d.bbox(pedestal, "-Y"),
        kind="revolute",
        axis="Y",
        range=(0, 360),
    )
    parts.append(crank_grp)

    return s3d.assembly("rmb_spiky_gumball_dispenser", *parts)
