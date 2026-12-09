"""Carved Polynesian tiki totem housing dual PA speakers seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
CONES = ("painted_metal", "#1B1D22")
TRIM = ("painted_metal", "#C9A24E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_base", 540, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_tower", 460, 1380), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_crown", 520, 150), *OAK), z=1500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_low", 280, 36), *CONES), y=-220, z=420, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_high", 280, 36), *CONES), y=-220, z=880, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_trim_low", 320, 20), *TRIM), y=-200, z=420, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_trim_high", 320, 20), *TRIM), y=-200, z=880, rx=90))
    return s3d.assembly("wf_carnival_tiki_speaker_tower", *parts)
