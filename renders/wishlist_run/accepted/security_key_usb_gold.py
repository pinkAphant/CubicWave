"""security_key_usb_gold — 48x18x14 mm FIDO security key dongle.

`plastic` (#24262B) body with a recessed `brass` (#E0B848) circular capacitive
touch pad and a keyring hole through the tail. Seated flush at z=0.
"""
import sand3d as s3d

BODY = ("plastic", "#24262B")
PAD = ("brass", "#E0B848")

W, D, H = 48, 18, 14


def build():
    body = s3d.at(s3d.material(s3d.box("key_body", 48, 18, 14), *BODY), z=0)
    body = s3d.cut(body, s3d.at(s3d.cylinder("keyring_hole", 8, 20), x=-16, z=-3))
    pad = s3d.at(s3d.material(s3d.cylinder("touch_pad", 12, 10), *PAD), x=8, z=4)
    return s3d.assembly("security_key_usb_gold", body, pad)
