"""Classic gable-top half-gallon milk carton 96x96x240 mm."""
import sand3d as s3d

WHITE = ("plastic", "#F4F5F7")
BLUE = ("plastic", "#2D6DB8")


def build():
    parts = []
    # body 96 x 96 x 176 with hollow core (keeps fill ratio down)
    body = s3d.material(s3d.box("milk_carton_body", 96, 96, 176), *WHITE)
    body = s3d.at(body, z=0)
    core = s3d.at(s3d.box("carton_inner_core", 80, 80, 150), z=24)
    body = s3d.cut(body, core)
    parts.append(body)
    # cobalt lower band wrapped around the body, offset from every body face
    band = s3d.material(s3d.box("cobalt_lower_band", 97, 97, 32), *BLUE)
    band = s3d.at(band, z=2)
    parts.append(band)
    # pitched gable roof: triangle prism extruded along X, embedded into body top
    gable_prof = s3d.poly([(-50, 0), (50, 0), (0, 46)])
    roof = s3d.material(s3d.extrude("gable_roof_fold", gable_prof, 100), *WHITE)
    roof = s3d.at(roof, x=-50, z=170, ry=90)
    parts.append(roof)
    # vertical sealed top ridge fin reaching z=240, embedded into the roof slopes
    fin = s3d.material(s3d.box("sealed_top_ridge_fin", 96, 12, 30), *WHITE)
    fin = s3d.at(fin, z=210)
    parts.append(fin)
    # white pour cap boss seated on the ridge
    with s3d.facets(8):
        cap = s3d.material(s3d.cylinder("pour_cap_boss", 28, 14), *WHITE)
    cap = s3d.at(cap, x=20, z=206)
    parts.append(cap)
    return s3d.assembly("kit_milk_carton", *parts)
