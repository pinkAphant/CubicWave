"""Carved bog-oak Celtic clarsach folk harp with 18 brass strings."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
BRASS = ("brass", "#D6A84A")
VELVET = ("velvet", "#2A1418")


def build():
    parts = []
    # Carved bog-oak plinth base seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("harp_plinth", 480, 740, 60), *WALNUT), x=0, y=0, z=0)
    parts.append(plinth)

    # Tapered soundbox at front (y=-280)
    soundbox = s3d.at(s3d.material(s3d.box("harp_soundbox", 180, 120, 1080), *WALNUT), x=0, y=-280, z=60)
    soundbox_top = s3d.at(s3d.material(s3d.box("harp_soundbox_top", 180, 120, 60), *WALNUT), x=0, y=-280, z=1140)
    parts.extend([soundbox, soundbox_top])

    # Curved harmonic pillar at back (y=+280)
    pillar = s3d.at(s3d.material(s3d.box("harp_pillar", 120, 120, 1180), *WALNUT), x=0, y=280, z=60)
    parts.append(pillar)

    # Sweeping upper neck arch connecting pillar to soundbox
    neck = s3d.at(s3d.material(s3d.box("harp_neck_arch", 140, 620, 60), *WALNUT), x=0, y=0, z=1220)
    parts.append(neck)

    # Velvet soundboard lining
    soundboard = s3d.at(s3d.material(s3d.box("harp_soundboard", 140, 16, 1020), *VELVET), x=0, y=-214, z=80)
    parts.append(soundboard)

    # 18 brass strings spanning from soundbox (y=-280) to pillar (y=+280)
    with s3d.facets(4):
        for i in range(18):
            sx = -75 + i * 8
            sz = 120 + i * 58
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"harp_string_{i}", 6, 560), *BRASS), x=sx, y=0, z=sz, rx=90))

    return s3d.assembly("wf_celtic_harp_clarsach_stand", *parts)
