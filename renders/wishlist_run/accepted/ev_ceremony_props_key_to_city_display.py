"""Stylized low-poly velvet-lined walnut presentation case propped open to show a 480 mm ornate brass skeleton key."""
import sand3d as s3d

WALNUT = ("walnut", "#583620")
VELVET = ("velvet", "#7A1C28")
BRASS = ("brass", "#E8C038")


def build():
    parts = []
    # Presentation case base seated at z=0 (680 x 280 x 120)
    case_base = s3d.at(
        s3d.material(s3d.box("presentation_case_base", 680, 280, 120), *WALNUT),
        z=0,
    )
    velvet_liner = s3d.at(
        s3d.material(s3d.box("velvet_liner", 620, 220, 24), *VELVET),
        z=116,
    )
    # Propped-open lid hinged at back (+Y)
    lid = s3d.at(
        s3d.material(s3d.box("presentation_case_lid", 680, 280, 32), *WALNUT),
        y=140,
        z=220,
        rx=-68,
    )
    lid_velvet = s3d.at(
        s3d.material(s3d.box("lid_velvet_lining", 620, 220, 16), *VELVET),
        y=132,
        z=208,
        rx=-68,
    )
    parts.extend([case_base, velvet_liner, lid, lid_velvet])

    # 480 mm ornate brass skeleton key resting on velvet liner
    with s3d.facets(12):
        bow = s3d.at(
            s3d.material(s3d.torus("key_ornate_bow", 96, 20), *BRASS),
            x=-180,
            z=140,
        )
        shaft = s3d.at(
            s3d.material(s3d.cylinder("key_shaft", 22, 340), *BRASS),
            x=-120,
            z=150,
            ry=90,
        )
        bit_1 = s3d.at(
            s3d.material(s3d.box("key_bit_1", 24, 64, 56), *BRASS),
            x=190,
            y=20,
            z=140,
        )
        bit_2 = s3d.at(
            s3d.material(s3d.box("key_bit_2", 24, 48, 40), *BRASS),
            x=230,
            y=12,
            z=140,
        )
        parts.extend([bow, shaft, bit_1, bit_2])

    return s3d.assembly("ev_ceremony_props_key_to_city_display", *parts)
