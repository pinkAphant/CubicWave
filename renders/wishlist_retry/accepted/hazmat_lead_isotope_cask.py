"""540x540x720 mm heavy lead-lined radioactive isotope transport cask."""
import math
import sand3d as s3d

STEEL = ("steel", "#52565C")
YELLOW = ("painted_metal", "#D4A624")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    # Welded forklift base channels seated at z=0
    for i, cy in enumerate((-180, 180)):
        skid = s3d.at(
            s3d.material(s3d.box("forklift_skid_%d" % i, 540, 90, 48), *STEEL),
            y=cy,
            z=0,
        )
        parts.append(skid)

    base_plate = s3d.at(
        s3d.material(s3d.box("cask_base_plate", 480, 480, 36), *STEEL),
        z=48,
    )
    parts.append(base_plate)

    with s3d.facets(18):
        body = s3d.at(
            s3d.material(s3d.cylinder("cask_body", 420, 520), *STEEL),
            z=84,
        )
        parts.append(body)

        # Radiation trefoil yellow band
        band = s3d.at(
            s3d.material(s3d.cylinder("trefoil_band", 432, 120), *YELLOW),
            z=300,
        )
        parts.append(band)

        # 12 radial cooling fins (kept within 540 mm dia)
        for i in range(12):
            ang = i * 30
            rad = 234
            fx = int(round(rad * math.cos(math.radians(ang))))
            fy = int(round(rad * math.sin(math.radians(ang))))
            fin = s3d.at(
                s3d.material(s3d.box("cask_fin_%d" % i, 72, 24, 420), *STEEL),
                x=fx,
                y=fy,
                z=120,
                rz=ang,
            )
            parts.append(fin)

    # 12-bolt top plug lid on revolute hinge
    with s3d.facets(12):
        lid_flange = s3d.at(
            s3d.material(s3d.cylinder("cask_lid_flange", 460, 48), *STEEL),
            z=604,
        )
        lid_plug = s3d.at(
            s3d.material(s3d.cylinder("cask_lid_plug", 340, 68), *YELLOW),
            z=652,
        )
        lid_group = s3d.group("cask_lid_group", lid_flange, lid_plug)

    lid_joint = s3d.joint(
        "cask_lid_hinge",
        lid_group,
        on=s3d.bbox(body, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 90),
    )

    return s3d.assembly("hazmat_lead_isotope_cask", *parts, lid_joint)
