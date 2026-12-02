#!/usr/bin/env python3
"""Seed redundant environments in the assembled, uncompressed standard R4 SD image."""
import argparse
import os
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path

MIB = 1 << 20
ENV_SIZE = 0x40000
FIT = bytes.fromhex('d00dfeed')


def pack(tool, source, tmp, media):
    dest = tmp / (media + '.bin')
    subprocess.run([tool, '-r', '-s', hex(ENV_SIZE), '-o', dest,
                    source / ('bananapi_bpi-r4_' + media + '_env')], check=True)
    data = dest.read_bytes()
    marker = b'bootcmd=bootmenu' if media == 'sdmmc' else b'r4_factory_seed=r4-emmc-ab-v1'
    if (len(data) != ENV_SIZE or marker not in data[5:].split(b'\0') or
            struct.unpack_from('<I', data)[0] != zlib.crc32(data[5:])):
        raise ValueError('unexpected ' + media + ' environment')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('image', 'mkenvimage', 'env_dir'):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, args.image.open('r+b') as image:
        size = os.fstat(image.fileno()).st_size
        for pos, magic in ((512, b'EFI PART'), (56*MIB+512, b'EFI PART'),
                           (12*MIB, FIT), (64*MIB, FIT)):
            image.seek(pos)
            if image.read(len(magic)) != magic:
                raise ValueError(f'unexpected image layout at {pos:#x}')
        sd, emmc = [pack(args.mkenvimage, args.env_dir, Path(tmp), m) for m in ('sdmmc', 'emmc')]
        writes = [(4*MIB, sd), (4*MIB+ENV_SIZE, sd), (57*MIB, emmc)]
        for pos, data in writes:
            image.seek(pos)
            if image.read(ENV_SIZE) not in (bytes(ENV_SIZE), data):
                raise ValueError(f'refusing to overwrite unexpected data at {pos:#x}')
        for pos, data in writes:
            image.seek(pos)
            image.write(data)
        image.flush()
        for pos, data in writes:
            image.seek(pos)
            if image.read(ENV_SIZE) != data:
                raise IOError('environment readback failed')
        if os.fstat(image.fileno()).st_size != size:
            raise IOError('image length changed')


if __name__ == '__main__':
    main()
