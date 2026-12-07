"""Stylized S-curved marble salamander park statue on stepped concrete-and-rock plinth."""
import sand3d as s3d

CONCRETE = ("concrete", "#8E9296")
ROCK = ("rock", "#6B7075")
MARBLE = ("marble", "#F2EFE9")


def build():
    parts = []
    # Elongated stepped concrete-and-rock plinth (1040 x 1780 x 440 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_concrete", 1040, 1780, 220), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_rock", 960, 1700, 220), *ROCK), z=220))

    # Sweeping 9-section S-curve marble salamander loft along Z, rotated rx=-90 to lie along Y
    with s3d.facets(8):
        secs = [
            (180, 0, -760, 44, 60),
            (-60, -20, -560, 120, 130),
            (-180, -40, -320, 220, 200),
            (-60, -60, -80, 280, 240),
            (120, -70, 160, 280, 240),
            (160, -80, 400, 240, 220),
            (60, -110, 560, 190, 200),
            (0, -150, 690, 240, 250),
            (0, -140, 810, 140, 160),
        ]
        loft_secs = [s3d.at(s3d.ellipse(w, h), x=sx, y=sy_z, z=sz_y) for sx, sy_z, sz_y, w, h in secs]
        body = s3d.material(s3d.loft("salamander_body", *loft_secs), *MARBLE)
        parts.append(s3d.at(body, y=25, z=480, rx=-90))

    # Raised ridge brows & dorsal spine crest ridge (max Z = 960 mm)
    parts.append(s3d.at(s3d.material(s3d.box("brow_left", 56, 90, 180), *MARBLE), x=-72, y=690, z=730))
    parts.append(s3d.at(s3d.material(s3d.box("brow_right", 56, 90, 180), *MARBLE), x=72, y=690, z=730))
    parts.append(s3d.at(s3d.material(s3d.box("crown_crest", 64, 140, 230), *MARBLE), y=660, z=730))
    for i, (cx, cy, cz) in enumerate(((-120, -260, 600), (0, -40, 640), (130, 220, 640)), 1):
        parts.append(s3d.at(s3d.material(s3d.wedge(f"spine_crest_{i}", 44, 160, 120, top=20), *MARBLE), x=cx, y=cy, z=cz))

    # Four splayed angled stubby legs planted solidly onto plinth top (z=436..620)
    with s3d.facets(6):
        leg_specs = [
            (-160, -280, -34), (40, -260, 34),
            (40, 260, -34), (240, 280, 34),
        ]
        for idx, (lx, ly, ang) in enumerate(leg_specs, 1):
            leg = s3d.material(s3d.cylinder(f"salamander_leg_{idx}", 110, 210), *MARBLE)
            parts.append(s3d.at(leg, x=lx, y=ly, z=436, ry=ang))

    return s3d.assembly("statue_marble_salamander", *parts)
