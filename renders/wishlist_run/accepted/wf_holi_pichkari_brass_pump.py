"""Traditional brass pichkari water-squirt syringe seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel", 42, 340), *BRASS), x=-290, z=60, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("nozzle", 24, 70, d2=48), *BRASS), x=50, z=60, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plunger_rod", 14, 180), *BRASS), x=-290, z=60, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("t_handle", 24, 90), *BRASS), x=-470, z=60, ry=90))
    return s3d.assembly("wf_holi_pichkari_brass_pump", *parts)
