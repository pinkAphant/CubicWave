"""Venetian ferro gondola prow ornament on plinth seated at z=0: polished chrome S-curved blade with six forward teeth and halberd crest."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
DARK = ("painted_metal", "#23282D")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth_base", 180, 44), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_stem", 64, 120), *DARK), z=44))
    # S-curved ferro blade built from stacked slabs
    for i in range(6):
        z = 164 + i * 62
        x = int(26 * (i / 5.0) ** 2)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_seg_{i}", 26, 120 - i * 10, 62), *CHROME), x=x, z=z))
    # six forward teeth along the leading edge
    for i in range(6):
        z = 180 + i * 56
        parts.append(s3d.at(s3d.material(s3d.box(f"tooth_{i}", 44, 16, 16), *CHROME), x=20, y=-62, z=z))
    # halberd crest at the top
    parts.append(s3d.at(s3d.material(s3d.box("crest_blade", 16, 110, 120), *CHROME), x=120, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("crest_spike", 16, 24, 150), *CHROME), x=120, z=530))
    return s3d.assembly("wf_euro_gondola_prow_finial", *parts)
