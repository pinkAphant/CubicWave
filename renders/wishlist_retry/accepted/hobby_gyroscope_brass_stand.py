"""Precision machined brass gyroscope spinning on a conical pedestal."""
import sand3d as s3d

BRASS = ("brass", "#E0B43E")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(8):
        # Conical steel pedestal cup seated at z=0
        pedestal = s3d.material(s3d.cone("gyro_pedestal", 110, 42, d2=36), *STEEL)
        parts.append(s3d.at(pedestal, z=0))

        # Chrome axle pin rising from pedestal
        axle = s3d.material(s3d.cylinder("gyro_axle", 12, 105), *CHROME)
        parts.append(s3d.at(axle, z=40))

        # Heavy brass flywheel rotor seated on axle
        rotor = s3d.material(s3d.cylinder("gyro_flywheel", 96, 22), *BRASS)
        parts.append(s3d.at(rotor, z=68))

        # Brass gimbal outer ring standing vertically around rotor
        gimbal = s3d.material(s3d.torus("gyro_gimbal_ring", 110, 10), *BRASS)
        parts.append(s3d.at(gimbal, z=90, rx=90))

    return s3d.assembly("hobby_gyroscope_brass_stand", *parts)
