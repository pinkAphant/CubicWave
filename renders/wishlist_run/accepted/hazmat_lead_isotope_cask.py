"""Heavy lead-lined radioactive isotope transport cask with hinged lid."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
YELLOW = ("painted_metal", "#D4A624")
DARK = ("painted_metal", "#24262A")


def build():
    parts = []
    with s3d.facets(18):
        # Welded forklift base channels at z=0
        for i, sy in enumerate((-1, 1)):
            skid = s3d.at(
                s3d.material(s3d.box(f"forklift_skid_{i}", 540, 64, 48), *STEEL),
                y=sy * 180,
                z=0,
            )
            parts.append(skid)

        base_plate = s3d.at(
            s3d.material(s3d.cylinder("cask_base_plate", 520, 36), *STEEL),
            z=48,
        )
        parts.append(base_plate)

        # Finned cylindrical body (z=84..620)
        body = s3d.at(
            s3d.material(s3d.cylinder("cask_body", 480, 536), *STEEL),
            z=84,
        )
        parts.append(body)

        # Radiation trefoil yellow band
        band = s3d.at(
            s3d.material(s3d.cylinder("trefoil_band", 496, 110), *YELLOW),
            z=320,
        )
        parts.append(band)

        # 6 vertical cooling fins
        for i in range(6):
            fin = s3d.at(
                s3d.material(s3d.box(f"cooling_fin_{i}", 24, 48, 420), *STEEL),
                x=0,
                y=252,
                z=120,
                rz=i * 60,
            )
            parts.append(fin)

        # Top flange collar
        top_flange = s3d.at(
            s3d.material(s3d.cylinder("top_flange", 520, 36), *STEEL),
            z=620,
        )
        parts.append(top_flange)

        # 12-bolt top plug lid on revolute hinge
        lid_disc = s3d.at(
            s3d.material(s3d.cylinder("cask_lid_disc", 460, 44), *DARK),
            z=656,
        )
        lid_boss = s3d.at(
            s3d.material(s3d.cylinder("cask_lid_boss", 180, 20), *YELLOW),
            z=700,
        )
        lid_group = s3d.group("cask_lid_group", lid_disc, lid_boss)
        s3d.joint(
            "cask_lid_hinge",
            lid_group,
            on=s3d.bbox(top_flange, "+X+Z"),
            kind="revolute",
            axis="Y",
            range=(0, 90),
        )
        parts.append(lid_group)

    return s3d.assembly("hazmat_lead_isotope_cask", *parts)
