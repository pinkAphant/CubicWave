"""Hinged windproof `painted_metal` (#384858) outdoor ashtray seated at z=0 with domed swivel lid and `brass` (#c49c42) finial."""
import sand3d as s3d

METAL = ("painted_metal", "#384858")
BRASS = ("brass", "#C49C42")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("windproof_base", 116, 48), z=0)
        base = s3d.shell(base, 10, open="+Z")
        lid = s3d.at(s3d.dome("swivel_dome_lid", 116, 24), z=48)
        finial = s3d.at(s3d.sphere("brass_finial", 16), z=70)
    hinge = s3d.at(s3d.box("rear_hinge", 32, 12, 16), y=52, z=42)
    return s3d.assembly("ashtray_windproof_lidded", s3d.material(base, *METAL), s3d.material(lid, *METAL), s3d.material(finial, *BRASS), s3d.material(hinge, *BRASS))
