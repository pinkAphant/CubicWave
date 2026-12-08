"""Gilded mikoshi portable festival shrine with twin carrying beams and phoenix finial."""
import sand3d as s3d

OAK = ("oak", "#4E2F1D")
LACQUER = ("painted_metal", "#1B1D22")
BRASS = ("brass", "#E2B644")
CRIMSON = ("painted_metal", "#9E1F2E")


def build():
    parts = []
    # Twin oak carrying beams seated at z=0
    for sx in (-1, 1):
        beam = s3d.at(s3d.material(s3d.box(f"carrying_beam_{sx}", 110, 1550, 110), *OAK), x=sx * 560, z=0)
        parts.append(beam)

    # Shrine base platform + 4 corner posts
    base = s3d.at(s3d.material(s3d.box("shrine_base", 1080, 1080, 120), *LACQUER), z=110)
    parts.append(base)

    with s3d.facets(8):
        for px in (-440, 440):
            for py in (-440, 440):
                post = s3d.at(s3d.material(s3d.cylinder(f"shrine_post_{px}_{py}", 90, 780), *CRIMSON), x=px, y=py, z=230)
                parts.append(post)

    # Hollowed black-lacquer shrine chamber
    chamber = s3d.at(s3d.material(s3d.box("shrine_chamber", 920, 920, 560), *LACQUER), z=230)
    chamber_cav = s3d.at(s3d.box("chamber_cav", 760, 760, 440), z=290)
    parts.append(s3d.cut(chamber, chamber_cav))

    # Gilded torii gate frame on front
    for sx in (-1, 1):
        torii_post = s3d.at(s3d.material(s3d.box(f"torii_post_{sx}", 70, 70, 620), *BRASS), x=sx * 320, y=-520, z=230)
        parts.append(torii_post)
    torii_beam = s3d.at(s3d.material(s3d.box("torii_kasagi", 860, 90, 80), *BRASS), y=-520, z=850)
    parts.append(torii_beam)

    # Sweeping black-lacquer roof + brass phoenix finial
    roof = s3d.at(s3d.material(s3d.wedge("shrine_roof", 1550, 1550, 320, top=260), *LACQUER), z=1010)
    parts.append(roof)

    with s3d.facets(6):
        finial_base = s3d.at(s3d.material(s3d.cylinder("phoenix_base", 140, 80), *BRASS), z=1330)
        finial_body = s3d.at(s3d.material(s3d.cone("phoenix_body", 110, 240, d2=30), *BRASS), z=1410)
        parts.extend([finial_base, finial_body])

    return s3d.assembly("wf_jp_mikoshi_portable_shrine", *parts)
