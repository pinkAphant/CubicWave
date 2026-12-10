"""Vice City C12 art_deco_gold valet booth seated at z=0: cream travertine and brushed brass octagonal valet kiosk with wrap-around glass windows and overhanging roof."""
import sand3d as s3d

TRAVERTINE = ("marble", "#EBE1CE")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#9FD4E8")
DARK = ("painted_metal", "#23282D")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("kiosk_plinth", 1200, 120), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_body", 1080, 1960), *TRAVERTINE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_brass_band", 1120, 80), *BRASS), z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_roof", 1200, 120), *BRASS), z=2080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_roof_crown", 700, 120), *TRAVERTINE), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("counter_shelf", 1200, 320, 60), *BRASS), y=-560, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("window_front", 620, 20, 760), *GLASS), y=-545, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("window_left", 20, 620, 760), *GLASS), x=-545, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("window_right", 20, 620, 760), *GLASS), x=545, z=1180))
    return s3d.assembly("vice_deco_valet_booth", *parts)
