"""Industrial rooftop HVAC chiller with twin fan shrouds and skid base."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
DARK = ("steel", "#2D323A")
FAN = ("plastic", "#1E2228")

W, D, H = 1800, 1200, 1150


def build():
    parts = []
    # Skid base rails at z=0..80
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(
            s3d.material(s3d.box("skid_rail_%d" % i, W, 80, 80), *DARK),
            y=sy * (D // 2 - 40),
            z=0,
        )
        parts.append(skid)

    # Main chiller cabinet (z=80..920)
    cabinet = s3d.at(
        s3d.material(s3d.box("chiller_cabinet", W, D, 840), *WHITE),
        z=80,
    )
    parts.append(cabinet)

    # Sky-blue louvered coil panels on front (-Y) and back (+Y)
    for i, sy in enumerate((-1, 1)):
        coil_panel = s3d.at(
            s3d.material(s3d.box("coil_panel_%d" % i, W - 160, 24, 560), *BLUE),
            y=sy * (D // 2 + 12),
            z=160,
        )
        parts.append(coil_panel)
        for j in range(4):
            louver = s3d.at(
                s3d.material(s3d.box("coil_louver_%d_%d" % (i, j), W - 240, 16, 24), *DARK),
                y=sy * (D // 2 + 24),
                z=220 + j * 130,
            )
            parts.append(louver)

    # Top cap trim (z=920..960)
    top_trim = s3d.at(
        s3d.material(s3d.box("top_trim", W + 40, D + 40, 40), *BLUE),
        z=920,
    )
    parts.append(top_trim)

    # Twin fan shrouds + fan blades (z=960..1150)
    with s3d.facets(8):
        for i, fx in enumerate((-480, 480)):
            shroud = s3d.at(
                s3d.material(s3d.cylinder("fan_shroud_%d" % i, 520, 150), *WHITE),
                x=fx,
                z=960,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder("fan_hub_%d" % i, 140, 40), *FAN),
                x=fx,
                z=1110,
            )
            parts.extend([shroud, hub])

    return s3d.assembly("roof_wht_hvac_chiller", *parts)
