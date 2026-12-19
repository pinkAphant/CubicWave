"""Mobile festival bratwurst & pretzel concession trailer with fold-up serving awning."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("painted_metal", "#22262C")
RUBBER = ("rubber", "#1C1E22")
AWNING = ("painted_metal", "#B83228")
SIGN = ("painted_metal", "#E8B838")


def build():
    parts = []
    # Twin trailer wheels + undercarriage axle seated at z=0
    with s3d.facets(12):
        for side, wx in (("left", -720), ("right", 720)):
            wheel = s3d.at(s3d.cylinder(f"trailer_wheel_{side}", 420, 110), x=wx, y=0, z=210, ry=90)
            parts.append(s3d.material(wheel, *RUBBER))
    axle = s3d.at(s3d.box("trailer_axle", 1560, 80, 80), x=0, y=0, z=170)
    tongue = s3d.at(s3d.box("tow_drawbar", 920, 60, 60), x=-1620, y=0, z=240)
    parts.extend([s3d.material(axle, *DARK), s3d.material(tongue, *DARK)])

    # Brushed steel kiosk body (2400 x 1060 x 1560 at y=+60, z=220..1780)
    body = s3d.at(s3d.box("kiosk_body", 2400, 1060, 1560), x=0, y=60, z=220)
    body = s3d.cut(body, s3d.at(s3d.box("serving_window_cut", 1200, 200, 560), x=0, y=-460, z=960))
    parts.append(s3d.material(body, *STEEL))

    # Fold-up serving awning hinged along top front edge
    awning = s3d.at(s3d.box("serving_awning", 2320, 620, 40), x=0, y=-780, z=1740)
    awning_grp = s3d.group("awning_hinge_grp", s3d.material(awning, *AWNING))
    parts.append(s3d.joint("awning_hinge", awning_grp, on=s3d.bbox(body, "-Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    # Roof pretzel sign box (top at z=2050)
    sign_box = s3d.at(s3d.box("roof_sign_box", 1100, 220, 270), x=0, y=60, z=1780)
    parts.append(s3d.material(sign_box, *SIGN))

    return s3d.assembly("wf_euro_sausage_grill_trailer", *parts)
