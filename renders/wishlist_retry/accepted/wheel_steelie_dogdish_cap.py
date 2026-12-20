"""220x660x660 mm vintage steelie wheel with dog-dish hubcap seated at z=0:
`rubber` (#1e2024) tire on a `painted_metal` (#383c42) stamped steel rim with a
domed `chrome` (#cfd6dc) center hubcap (`s3d.facets(14)`)."""
import sand3d as s3d

TIRE = ("rubber", "#1e2024")
RIM = ("painted_metal", "#383c42")
CAP = ("chrome", "#cfd6dc")


def build():
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.torus("tire", 520, 140), *TIRE), z=330, rx=90)
        rim = s3d.at(s3d.material(s3d.cylinder("stamped_steel_rim", 420, 120), *RIM),
                     z=330, rx=90)
        cap = s3d.at(s3d.material(s3d.sphere("domed_hubcap", 220), *CAP),
                     z=330, rx=90)
    return s3d.assembly("wheel_steelie_dogdish_cap", tire, rim, cap)
