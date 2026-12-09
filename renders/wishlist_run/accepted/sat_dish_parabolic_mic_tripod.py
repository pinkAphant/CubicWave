"""Tripod-mounted acoustic parabolic listening dish with central foam-tipped mic."""
import sand3d as s3d

ALU = ("aluminium", "#969CA2")
GLASS = ("glass", "#CDE4EA")
FOAM = ("plastic", "#24262A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 1080), *ALU),
                x=0,
                y=260,
                z=0,
                rx=-14,
                rz=i * 120,
            )
            parts.append(leg)
        hub = s3d.at(s3d.material(s3d.cylinder("tripod_hub", 120, 120), *ALU), z=960)
        parts.append(hub)

    with s3d.facets(18):
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("parabolic_bowl", 600, 180), *GLASS), z=1220)
        bowl_cut = s3d.at(s3d.cylinder("parabolic_cavity", 520, 160), z=1260)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)

        mic_stem = s3d.at(s3d.material(s3d.cylinder("mic_stem", 24, 220), *ALU), z=1260)
        mic_foam = s3d.at(s3d.material(s3d.sphere("foam_mic_tip", 64), *FOAM), z=1460)
        parts.extend([mic_stem, mic_foam])

    return s3d.assembly("sat_dish_parabolic_mic_tripod", *parts)
