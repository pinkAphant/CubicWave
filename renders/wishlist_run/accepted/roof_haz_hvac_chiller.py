"""Industrial gray and safety-yellow rooftop HVAC chiller with twin fan shrouds."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#e5b822")
DARK = ("steel", "#23262A")


def build():
    parts = []
    # Skid base frame at z=0
    skid = s3d.at(s3d.material(s3d.box("chiller_skid_base", 1150, 1800, 80), *DARK), z=0)
    parts.append(skid)

    # Main chiller cabinet (1080 x 1720 x 1120)
    cabinet = s3d.at(s3d.material(s3d.box("chiller_cabinet", 1080, 1720, 1120), *GRAY), z=80)
    parts.append(cabinet)

    # Safety-yellow top cap & side louvered coil panels
    top_cap = s3d.at(s3d.material(s3d.box("chiller_top_cap", 1100, 1740, 60), *YELLOW), z=1200)
    parts.append(top_cap)

    for side, sx in [("left", -555), ("right", 555)]:
        for lz in [260, 520, 780]:
            louver = s3d.at(
                s3d.material(s3d.box(f"coil_louver_{side}_{lz}", 40, 1480, 80), *YELLOW),
                x=sx,
                z=lz,
            )
            parts.append(louver)

    # Twin top fan shrouds with 8-facet blades
    with s3d.facets(8):
        for idx, fy in enumerate([-440, 440]):
            shroud = s3d.at(
                s3d.material(s3d.cylinder(f"fan_shroud_{idx}", 520, 140), *DARK),
                x=0,
                y=fy,
                z=1260,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"fan_hub_{idx}", 140, 160), *YELLOW),
                x=0,
                y=fy,
                z=1260,
            )
            parts.extend([shroud, hub])

    return s3d.assembly("roof_haz_hvac_chiller", *parts)
