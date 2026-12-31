#!/usr/bin/env python3
"""Check a release of this repository: python3 verify.py <board>.release [<image>.bin]

Checks that the .release file has exactly the form a device accepts and was signed with one of the keys in keys.txt, and that the image has the size and the SHA-256 it names. Without an image only the
signature is checked. Prints OK and ends with 0, or says what is wrong and ends with 1. Needs Python 3.9 or newer and the `openssl` command; nothing is sent anywhere.

SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""
import argparse
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

NUMBER = r"(?:0|[1-9][0-9]{0,9})"
FORM = re.compile(
    r"molt-release 1\n"
    r"board (?P<board>[a-z0-9-]+)\n"
    r"epoch (?P<epoch>%(n)s)\n"
    r"version (?P<version>v%(n)s\.%(n)s\.%(n)s)\n"
    r"size (?P<size>%(n)s)\n"
    r"sha256 (?P<sha256>[0-9a-f]{64})\n"
    r"image (?P<image>https://[!-~]{1,292})\n"
    r"commit (?P<commit>[0-9a-z.+-]{1,80})\n"
    r"signature (?P<signature>[0-9a-f]{128})\n" % {"n": NUMBER})
# SubjectPublicKeyInfo of an uncompressed P-256 point: this, then the 65 bytes
KEY_HEAD = bytes.fromhex("3059301306072a8648ce3d020106082a8648ce3d030107034200")


class Refused(Exception):
    pass


def read_keys(text):
    keys = re.findall(r"^(main|spare) (04[0-9a-f]{128})$", text, re.M)
    if not keys:
        raise Refused("keys.txt has no key")
    return [(name, bytes.fromhex(value)) for name, value in keys]


def der_signature(raw):
    def number(b):
        b = b.lstrip(b"\0") or b"\0"
        b = b"\0" + b if b[0] & 0x80 else b
        return b"\x02" + bytes([len(b)]) + b
    body = number(raw[:32]) + number(raw[32:])
    return b"\x30" + bytes([len(body)]) + body


def signed_by(point, message, signature):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "key").write_bytes(KEY_HEAD + point)
        (d / "sig").write_bytes(der_signature(signature))
        (d / "msg").write_bytes(message)
        try:
            pem = subprocess.run(["openssl", "pkey", "-pubin", "-inform", "DER", "-in", str(d / "key"), "-out", str(d / "pem")], capture_output=True)
            if pem.returncode:
                raise Refused("openssl does not take a key of keys.txt")
            r = subprocess.run(["openssl", "dgst", "-sha256", "-verify", str(d / "pem"), "-signature", str(d / "sig"), str(d / "msg")], capture_output=True)
        except FileNotFoundError:
            raise Refused("the openssl command is not installed") from None
        return r.returncode == 0


def check(release, keys, image=None):
    """{field: value, "key": "main" or "spare"}; Refused when something does not match."""
    try:
        text = release.decode("ascii")
    except UnicodeDecodeError:
        raise Refused("the .release file is not plain text") from None
    m = FORM.fullmatch(text)
    if not m or len(release) > 1024:
        raise Refused("the .release file does not have the form of a release")
    facts = m.groupdict()
    message = release[:m.start("signature") - len("signature ")]
    facts["key"] = next((name for name, point in keys if signed_by(point, message, bytes.fromhex(facts["signature"]))), None)
    if facts["key"] is None:
        raise Refused("the signature was not made with a key of keys.txt")
    if image is not None:
        if len(image) != int(facts["size"]):
            raise Refused("the image has %d bytes, the signed file says %s" % (len(image), facts["size"]))
        if hashlib.sha256(image).hexdigest() != facts["sha256"]:
            raise Refused("the SHA-256 of the image is not the one in the signed file")
    return facts


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("release", type=Path)
    ap.add_argument("image", type=Path, nargs="?")
    ap.add_argument("--keys", type=Path, default=Path(__file__).resolve().parent / "keys.txt")
    a = ap.parse_args(argv)
    try:
        facts = check(a.release.read_bytes(), read_keys(a.keys.read_text(encoding="utf-8")), a.image.read_bytes() if a.image else None)
    except (Refused, OSError) as e:
        print("NOT OK: %s" % e, file=sys.stderr)
        return 1
    for name in ("board", "version", "commit", "image"):
        print("%-8s %s" % (name, facts[name]))
    print("OK: signed with the %s key%s" % (facts["key"], ", and the image is the signed one" if a.image else "; no image was given, so only the signature was checked"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
