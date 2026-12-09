"""Ceremonial festival standard draped in woven Kente cloth (480x480x2250mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
BRASS = ("brass", "#D6A84A")
KENTE_GOLD = ("fabric", "#E0B030")
KENTE_GREEN = ("fabric", "#1F6B38")
KENTE_CRIMSON = ("fabric", "#A82222")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("kente_base", 480, 60), *WALNUT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kente_pole", 48, 2080), *WALNUT), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("kente_finial", 90), *BRASS), z=2140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kente_crossbar", 28, 420), *BRASS), x=-210, z=2020, ry=90))
    # Striped woven Kente cloth banner
    for i, mat in enumerate((KENTE_GOLD, KENTE_GREEN, KENTE_CRIMSON, KENTE_GOLD, KENTE_GREEN)):
        parts.append(s3d.at(s3d.material(s3d.box(f"kente_stripe_{i}", 110, 16, 1200), *mat), x=-110 + i * 110, z=780))
    return s3d.assembly("wf_african_kente_banner_pole", *parts)
