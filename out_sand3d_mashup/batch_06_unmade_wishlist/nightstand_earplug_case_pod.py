"""Anodized aluminum screw-top earplug capsule with keyring and foam plugs (68x32x32 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#3A86FF")
CHROME = ("chrome", "#D8DEE6")
FOAM = ("foam", "#FF9F1C")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_body", 28, 44), *ALU), x=-22, z=14, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("pod_keyring", 22, 3), *CHROME), x=-32, z=14))
        parts.append(s3d.at(s3d.material(s3d.cone("earplug_1", 12, 22, 8), *FOAM), x=28, y=-10, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("earplug_2", 12, 22, 8), *FOAM), x=28, y=10, z=0))
    return s3d.assembly("nightstand_earplug_case_pod", *parts)
