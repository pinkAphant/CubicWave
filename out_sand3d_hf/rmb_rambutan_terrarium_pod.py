"""Sci-fi botanical rambutan terrarium pod with brushed-steel base, glass dome, soil bed, and spiky crimson flora."""
import sand3d as s3d

STEEL = ("brushed_steel", "#98A0A8")
COPPER = ("copper", "#C67242")
SOIL = ("soil", "#4B3526")
CRIMSON = ("painted_metal", "#C01D3D")
LEAF = ("leaf", "#56B847")
GLASS = ("glass", "#DDF2F8")


def build():
    parts = []
    with s3d.facets(12):
        # Brushed steel octagonal base & rim
        base = s3d.at(s3d.material(s3d.cylinder("pod_base", 420, 80), *STEEL), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("copper_collar", 380, 36), *COPPER), z=80)

        # Soil bed (sits on base inside collar, offset 4mm below collar top)
        soil = s3d.at(s3d.material(s3d.cylinder("soil_bed", 320, 44), *SOIL), z=108)

        # Rambutan specimen inside: stem + crimson body + lime spikes
        stem = s3d.at(s3d.material(s3d.cylinder("flora_stem", 34, 70), *LEAF), z=152)
        fruit_body = s3d.at(s3d.material(s3d.sphere("rambutan_flora_core", 130), *CRIMSON), z=210)
        parts.extend([base, collar, soil, stem, fruit_body])

        for i, (sx, sy, sz) in enumerate([
            (0, 0, 340), (60, 0, 290), (-60, 0, 290), (0, 60, 290), (0, -60, 290)
        ]):
            spike = s3d.at(
                s3d.material(s3d.cone(f"flora_spike_{i}", 26, 56, d2=10), *LEAF),
                x=sx,
                y=sy,
                z=sz,
            )
            parts.append(spike)

        # Outer transparent glass dome (seated on copper_collar at z=116)
        glass_wall = s3d.at(
            s3d.material(s3d.tube("terrarium_glass_wall", 360, 344, 300), *GLASS),
            z=116,
        )
        cap_ring = s3d.at(s3d.material(s3d.cylinder("top_sensor_cap", 370, 32), *COPPER), z=416)
        spire = s3d.at(s3d.material(s3d.cone("sensor_spire", 40, 84, d2=12), *STEEL), z=448)
        parts.extend([glass_wall, cap_ring, spire])

    return s3d.assembly("rmb_rambutan_terrarium_pod", *parts)
