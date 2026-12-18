"""Segmented natural pine bamboo water pipe seated at z=0 with carved node rings, wrapped bark twine bands, and brass downstem."""
import sand3d as s3d

PINE = ("pine", "#A8844C")
BARK = ("bark", "#6E5034")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    with s3d.facets(6):
        # Lower bamboo chamber (z=0..260)
        lower = s3d.at(s3d.material(s3d.cylinder("bamboo_tube", 110, 260), *PINE), z=0)
        parts.append(lower)

        # Carved node rings (wider 128mm bamboo nodes)
        for i, nz in enumerate((90, 180)):
            ring = s3d.at(s3d.material(s3d.cylinder(f"node_ring_{i}", 128, 18), *PINE), z=nz)
            parts.append(ring)

        # Wrapped bark twine bands
        for i, bz in enumerate((20, 240)):
            band = s3d.at(s3d.material(s3d.cylinder(f"twine_band_{i}", 116, 14), *BARK), z=bz)
            parts.append(band)

        # Upper tapered bamboo mouthpiece neck (z=260..440)
        neck = s3d.at(s3d.material(s3d.cone("mouthpiece_neck", 104, 180, d2=56), *PINE), z=260)
        parts.append(neck)

        # Brass downstem connecting lower chamber to bowl
        stem = s3d.at(s3d.material(s3d.cylinder("brass_downstem", 18, 120), *BRASS), x=0, y=-42, z=80)
        parts.append(stem)

    return s3d.assembly("bong_bamboo_tall", *parts)
