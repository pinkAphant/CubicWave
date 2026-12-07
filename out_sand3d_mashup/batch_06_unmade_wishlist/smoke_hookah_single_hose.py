"""Ornate brass and cobalt glass single-hose hookah shisha with coal tray (180x180x560 mm)."""
import sand3d as s3d

GLASS = ("glass", "#2357A8")
BRASS = ("brass", "#E0B43E")
CLAY = ("ceramic", "#9C4A2D")
HOSE = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        vase_prof = s3d.poly([(0, 0), (76, 0), (88, 68), (52, 145), (34, 210), (0, 210)])
        parts.append(s3d.material(s3d.revolve("hookah_vase", vase_prof), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_stem", 28, 260), *BRASS), z=210))
        parts.append(s3d.at(s3d.material(s3d.cone("coal_tray", 160, 14, 42), *BRASS), z=430))
        parts.append(s3d.at(s3d.material(s3d.cone("clay_bowl", 36, 56, 68), *CLAY), z=470))
        parts.append(s3d.at(s3d.material(s3d.torus("hose_coil", 120, 16), *HOSE), x=64, z=190, ry=65))
    return s3d.assembly("smoke_hookah_single_hose", *parts)
