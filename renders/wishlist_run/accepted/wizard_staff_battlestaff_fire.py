"""Fire Battlestaff: banded walnut polearm shaft, brass flame-prong crown, faceted ruby fire orb."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#D8A84E")
FIRE = ("light", "#FF4418")


def build():
    parts = []
    with s3d.facets(10):
        # Base collar seated at z=0
        base_collar = s3d.at(s3d.material(s3d.cylinder("staff_base_collar", 56, 48), *BRASS), z=0)
        # Main walnut shaft (z=48..1420)
        shaft = s3d.at(s3d.material(s3d.cylinder("walnut_shaft", 36, 1372), *WALNUT), z=48)
        # Brass grip bands along shaft
        for i, bz in enumerate((320, 680, 1040)):
            band = s3d.at(s3d.material(s3d.cylinder(f"shaft_band_{i}", 46, 24), *BRASS), z=bz)
            parts.append(band)
        parts.extend([base_collar, shaft])

        # Brass flame-prong crown (z=1420..1600)
        crown_cup = s3d.at(s3d.material(s3d.cone("crown_cup", 44, 120, d2=140), *BRASS), z=1420)
        parts.append(crown_cup)
        for i in range(4):
            prong = s3d.at(
                s3d.material(s3d.cone(f"crown_prong_{i}", 28, 160, d2=10), *BRASS),
                x=0,
                y=62,
                z=1480,
                rx=-14,
                rz=i * 90,
            )
            parts.append(prong)

        # Faceted ruby fire orb (d=180, z=1600..1780)
        orb = s3d.at(s3d.material(s3d.sphere("fire_orb", 180), *FIRE), z=1600)
        parts.append(orb)

    return s3d.assembly("wizard_staff_battlestaff_fire", *parts)
