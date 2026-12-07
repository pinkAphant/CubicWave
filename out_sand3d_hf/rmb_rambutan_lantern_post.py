"""Tropical rambutan street lantern with basalt plinth, walnut post, crimson perforated cage, and amber light core."""
import sand3d as s3d

BASALT = ("rock", "#4C5157")
WALNUT = ("walnut", "#5A3822")
CRIMSON = ("painted_metal", "#B61E3A")
BRASS = ("brass", "#D6AA42")
AMBER = ("light", "#FFBE42")


def build():
    parts = []
    plinth = s3d.at(s3d.material(s3d.box("basalt_plinth", 320, 320, 120), *BASALT), z=0)
    parts.append(plinth)

    with s3d.facets(12):
        step = s3d.at(s3d.material(s3d.cylinder("plinth_collar", 220, 60), *BASALT), z=120)
        post = s3d.at(s3d.material(s3d.cylinder("walnut_post", 110, 1180), *WALNUT), z=180)
        tray = s3d.at(s3d.material(s3d.cylinder("lantern_tray", 280, 36), *BRASS), z=1360)
        core = s3d.at(s3d.material(s3d.cylinder("amber_light_core", 140, 240), *AMBER), z=1396)
        parts.extend([step, post, tray, core])

        # 6 crimson vertical ribs around the glowing core
        for i in range(6):
            import math
            ang = i * 60
            rx = int(round(115 * math.cos(math.radians(ang))))
            ry = int(round(115 * math.sin(math.radians(ang))))
            rib = s3d.at(
                s3d.material(s3d.cylinder(f"cage_rib_{i}", 26, 240), *CRIMSON),
                x=rx,
                y=ry,
                z=1396,
            )
            parts.append(rib)

        cap_ring = s3d.at(s3d.material(s3d.cylinder("lantern_cap_ring", 290, 34), *CRIMSON), z=1636)
        cap_cone = s3d.at(s3d.material(s3d.cone("lantern_cap_cone", 270, 120, d2=60), *CRIMSON), z=1670)
        finial = s3d.at(s3d.material(s3d.cone("brass_spike_finial", 48, 90, d2=14), *BRASS), z=1790)
        parts.extend([cap_ring, cap_cone, finial])

    return s3d.assembly("rmb_rambutan_lantern_post", *parts)
