"""Perforated chrome hookah coal carrier basket with arched handle, coals, and tongs."""
import sand3d as s3d

CHROME = ("chrome", "#B8C0C8")
COAL = ("light", "#FF641A")


def build():
    with s3d.facets(12):
        basket = s3d.cylinder("coal_basket", 148, 110)
        basket = s3d.at(basket, z=0)
        basket = s3d.shell(basket, 10, open="+Z")
        basket = s3d.material(basket, *CHROME)

    with s3d.facets(6):
        coals = s3d.sphere("hot_coconut_coals", 110)
        coals = s3d.at(coals, z=10)
        coals = s3d.material(coals, *COAL)

    # Upright arched handle rising to z=280
    handle = s3d.wire("arched_handle", [(-64, 0, 100), (-64, 0, 216), (0, 0, 280), (64, 0, 216), (64, 0, 100)], 10)
    handle = s3d.material(handle, *CHROME)

    # Side tongs resting across the rim
    tong_a = s3d.at(s3d.material(s3d.box("tong_arm_a", 10, 10, 160), *CHROME), x=62, y=-20, z=120, ry=-18)
    tong_b = s3d.at(s3d.material(s3d.box("tong_arm_b", 10, 10, 160), *CHROME), x=62, y=20, z=120, ry=-18)

    return s3d.assembly("hookah_coal_carrier_basket", basket, coals, handle, tong_a, tong_b)
