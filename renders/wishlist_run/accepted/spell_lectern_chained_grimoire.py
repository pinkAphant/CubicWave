"""Chained Forbidden Grimoire Altar 680x580x1350 mm seated at z=0: rock pedestal wrapped in steel chains padlocked around a thick leather tome with glowing sigil."""
import sand3d as s3d

ROCK = ("rock", "#3C3E44")
STEEL = ("steel", "#2A2E34")
LEATHER = ("leather", "#421C28")
GLOW = ("light", "#FF3868")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 520, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_shaft", 340, 820), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 560, 90), *ROCK), z=940))
        # thick leather tome lying on the cap
        parts.append(s3d.at(s3d.material(s3d.box("tome_cover", 420, 320, 70), *LEATHER), z=1030))
        parts.append(s3d.at(s3d.material(s3d.box("tome_pages", 380, 280, 60), *GLOW), z=1100))
        parts.append(s3d.at(s3d.material(s3d.box("tome_spine", 40, 320, 130), *LEATHER), x=-210, z=1030))
        # glowing sigil ring floating above the open tome
        parts.append(s3d.at(s3d.material(s3d.torus("sigil_ring", 260, 24), *GLOW), z=1240))
        # steel chains wrapped around pedestal and tome
        for i, zc in enumerate((300, 560, 820)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"chain_wrap_{i}", 400, 30), *STEEL), z=zc))
        parts.append(s3d.at(s3d.material(s3d.box("padlock", 90, 40, 110), *STEEL), y=-210, z=520))
    return s3d.assembly("spell_lectern_chained_grimoire", *parts)
