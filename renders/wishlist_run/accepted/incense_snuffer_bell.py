"""Turned brass incense & candle snuffer bell seated on a small circular walnut coaster base."""
import sand3d as s3d

BRASS = ("brass", "#c29a3e")
WALNUT = ("walnut", "#6a482e")

COASTER_D = 64
COASTER_H = 12
BELL_D = 56
BELL_H = 104
STEM_D = 12


def build():
    with s3d.facets(12):
        coaster = s3d.at(
            s3d.material(s3d.cylinder("walnut_coaster", COASTER_D, COASTER_H), *WALNUT),
            z=0,
        )
        bell = s3d.at(
            s3d.material(s3d.cone("snuffer_bell", BELL_D, BELL_H, d2=12), *BRASS),
            z=COASTER_H,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("snuffer_stem", STEM_D, 22), *BRASS),
            z=COASTER_H + BELL_H,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("snuffer_finial", 16), *BRASS),
            z=COASTER_H + BELL_H + 22,
        )

    return s3d.assembly("incense_snuffer_bell", coaster, bell, stem, finial)
