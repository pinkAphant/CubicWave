"""Ornate Victorian scrolled ironwork ferris gondola with brass lanterns and velvet bench."""
import sand3d as s3d

METAL = ("painted_metal", "#1F5A46")
BRASS = ("brass", "#D8AE42")
VELVET = ("velvet", "#982028")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Suspension yoke arms & crossbar at z=1950
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_{sx}", 44, 44, 320), *STEEL), x=sx, z=1630))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_crossbar", 1280, 48, 48), *STEEL), z=1902))

    # Ornate scrolled ironwork gondola tub (z=240..1080)
    parts.append(s3d.at(s3d.material(s3d.box("gondola_floor", 1320, 1120, 60), *METAL), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("gondola_back", 1320, 60, 780), *METAL), y=530, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("gondola_front", 1320, 60, 520), *METAL), y=-530, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("gondola_side_l", 60, 1000, 780), *METAL), x=-630, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("gondola_side_r", 60, 1000, 780), *METAL), x=630, z=300))

    # Brass corner lanterns (4 corners)
    for lx in (-620, 620):
        for ly in (-520, 520):
            parts.append(s3d.at(s3d.material(s3d.box(f"lantern_{lx}_{ly}", 120, 120, 180), *BRASS), x=lx, y=ly, z=820))

    # Cushed velvet bench inside
    parts.append(s3d.at(s3d.material(s3d.box("velvet_bench", 1140, 420, 140), *VELVET), y=260, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("velvet_backrest", 1140, 100, 420), *VELVET), y=440, z=440))

    return s3d.assembly("ev_ferris_gondola_lantern_carriage", *parts)
