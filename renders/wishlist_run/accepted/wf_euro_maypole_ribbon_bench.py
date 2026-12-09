"""Octagonal wrap-around oak tree bench for maypole plaza seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
IRON = ("steel", "#2D323A")


def build():
    parts = []
    with s3d.facets(8):
        # 8 radial oak slatted seat wedges around central tree trunk opening
        for i in range(8):
            ang = i * 45
            slat = s3d.at(
                s3d.material(s3d.box(f"seat_slat_{i}", 320, 420, 48), *OAK),
                x=0,
                y=490,
                z=420,
                rz=ang,
            )
            parts.append(slat)

        # Central iron support ring under seat
        ring = s3d.at(
            s3d.material(s3d.tube("support_ring", 1040, 920, 40), *IRON),
            z=380,
        )
        parts.append(ring)

        # 8 outer iron legs seated at z=0
        for i in range(8):
            import math
            rad = math.radians(i * 45)
            lx = round(460 * math.cos(rad))
            ly = round(460 * math.sin(rad))
            leg = s3d.at(
                s3d.material(s3d.box(f"iron_leg_{i}", 48, 48, 380), *IRON),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

    return s3d.assembly("wf_euro_maypole_ribbon_bench", *parts)
