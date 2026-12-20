"""bench_floor_drip_pan_galv — 980x680x45 mm galvanized steel under-car oil drip pan seated at z=0: wide shallow stamped tray with rolled perimeter bead and corner pour spout."""
import sand3d as s3d

STEEL = ("steel", "#b8c0c8")


def build():
    parts = []
    tray = s3d.box("drip_pan_tray", 980, 680, 20)
    tray = s3d.shell(tray, 10, open="+Z")
    parts.append(s3d.material(s3d.at(tray, z=0), *STEEL))
    with s3d.facets(8):
        bead = s3d.wire("perimeter_bead", [(-480, -330, 30), (480, -330, 30), (480, 330, 30),
                                            (-480, 330, 30), (-480, -330, 30)], 20)
        parts.append(s3d.material(bead, *STEEL))
        spout = s3d.cone("pour_spout", 40, 40, d2=24)
        parts.append(s3d.material(s3d.at(spout, x=470, y=-320, z=20), *STEEL))
    return s3d.assembly("bench_floor_drip_pan_galv", *parts)
