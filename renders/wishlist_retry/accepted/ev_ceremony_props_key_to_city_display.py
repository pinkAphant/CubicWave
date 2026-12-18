"""Stylized low-poly velvet-lined walnut presentation case propped open to display an ornate brass skeleton key."""
import sand3d as s3d

WALNUT = ("walnut", "#583620")
VELVET = ("velvet", "#7A1C24")
BRASS = ("brass", "#E8C038")

WIDTH = 680
DEPTH = 280
HEIGHT = 520


def build():
    parts = []
    # Lower walnut presentation case (680 x 280 x 120 at z=0)
    case_base = s3d.at(
        s3d.material(s3d.box("walnut_case_base", WIDTH, DEPTH, 120), *WALNUT),
        z=0,
    )
    # Velvet-lined interior cushion (620 x 220 x 24 at z=120)
    velvet_liner = s3d.at(
        s3d.material(s3d.box("velvet_case_liner", 620, 220, 24), *VELVET),
        z=120,
    )
    parts.extend([case_base, velvet_liner])

    # Propped-open lid hinged at the back (+Y) rising to z=520
    lid = s3d.at(
        s3d.material(s3d.box("walnut_case_lid", WIDTH, 28, HEIGHT - 120), *WALNUT),
        y=DEPTH // 2 - 14,
        z=120,
    )
    lid_velvet = s3d.at(
        s3d.material(s3d.box("velvet_lid_lining", 620, 12, 340), *VELVET),
        y=DEPTH // 2 - 28,
        z=150,
    )
    parts.extend([lid, lid_velvet])

    # 480 mm ornate brass skeleton key lying across the velvet liner
    with s3d.facets(12):
        bow = s3d.at(
            s3d.material(s3d.torus("key_ornate_bow", 110, 22), *BRASS),
            x=-190,
            z=144,
        )
        shaft = s3d.at(
            s3d.material(s3d.cylinder("key_shaft", 22, 370), *BRASS),
            x=-135,
            z=155,
            ry=90,
        )
        bit_1 = s3d.at(
            s3d.material(s3d.box("key_bit_1", 24, 64, 56), *BRASS),
            x=228,
            y=22,
            z=144,
        )
        bit_2 = s3d.at(
            s3d.material(s3d.box("key_bit_2", 24, 52, 44), *BRASS),
            x=180,
            y=28,
            z=144,
        )
        parts.extend([bow, shaft, bit_1, bit_2])

    return s3d.assembly("ev_ceremony_props_key_to_city_display", *parts)
