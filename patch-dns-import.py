"""Route PreForm 3.66.0.679's DNS imports through a compatibility DLL."""

import hashlib
from pathlib import Path
import sys


# Revalidate the DNS imports and update this hash when upgrading PreForm.
# The compatibility DLL supports DnsFree, DnsStartMulticastQuery, and
# DnsStopMulticastQuery.
EXPECTED_SHA256 = '2bf916d9b27a97b1cbadb2fd8b36999432b115080c2c8fee01365d0223e27a97'


def patch(path):
    path = Path(path)
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError('Expected the unmodified PreForm 3.66.0.679 executable')

    original = b'DNSAPI.dll\0'
    replacement = b'pf-dns.dll\0'
    if data.count(original) != 1:
        raise ValueError('Expected exactly one DNSAPI.dll name')
    # Same-length replacement preserves the PE layout and all other imports.
    path.write_bytes(data.replace(original, replacement))


if __name__ == '__main__':
    patch(sys.argv[1])
