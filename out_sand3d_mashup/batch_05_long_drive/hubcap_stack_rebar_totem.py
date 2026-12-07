"""Desert roadside marker totem: 6 alternating hubcaps skewered on a vertical rebar stake (380x380x960 mm)."""
import sand3d as s3d

REBAR = ("steel", "#5E3C28")
CHROME = ("chrome", "#CFD6DC")
RUST = ("steel", "#74452A")
CONCRETE = ("concrete", "#9A968C")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("base_block", 290, 95), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rebar_rod", 24, 920), *REBAR), z=40))
        for i in range(6):
            mat = CHROME if i % 2 == 0 else RUST
            d = 370 - i * 24
            parts.append(s3d.at(s3d.material(s3d.cone(f"cap_{i}", d, 48, d2=d - 110), *mat), z=160 + i * 125))
    asm = s3d.assembly("hubcap_stack_rebar_totem", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
