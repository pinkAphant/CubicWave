"""Traditional brass pichkari water-squirt syringe with T-handle plunger."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
DARK_BRASS = ("brass", "#9C732B")


def build():
    parts = []
    with s3d.facets(12):
        # Horizontal brass barrel along X (x=-240..+100, d=72 -> y=-36..+36, z=24..96)
        barrel = s3d.at(s3d.material(s3d.cylinder("brass_barrel", 72, 340), *BRASS), x=-240, z=60, ry=90)
        # Flared spray nozzle at +X end (x=+100..+240, d=90 -> y=-45..+45)
        nozzle = s3d.at(s3d.material(s3d.cone("spray_nozzle", 44, 140, d2=90), *BRASS), x=100, z=60, ry=90)
        # Rear plunger rod + T-handle crossbar (x=-290..-240)
        rod = s3d.at(s3d.material(s3d.cylinder("plunger_rod", 20, 110), *DARK_BRASS), x=-350, z=60, ry=90)
        t_handle = s3d.at(s3d.material(s3d.cylinder("t_handle_bar", 24, 90), *DARK_BRASS), x=-265, y=-45, z=60, rx=-90)
        parts.extend([barrel, nozzle, rod, t_handle])

    # Cradle foot connecting barrel/nozzle to z=0
    cradle = s3d.at(s3d.material(s3d.box("cradle_foot", 140, 48, 28), *DARK_BRASS), x=-70, z=0)
    parts.append(cradle)

    return s3d.assembly("wf_holi_pichkari_brass_pump", *parts)
