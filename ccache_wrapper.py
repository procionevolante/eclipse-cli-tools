#!/bin/python3

import subprocess
import sys
import os

if __name__ == '__main__':
    base_dir = 'C:/NXP/S32DS.3.5/S32DS/build_tools/gcc_v10.2/gcc-10.2-arm32-eabi/bin'
    cc = f'{base_dir}/original-arm-none-eabi-gcc.exe'
    ccache_bin = f'{os.environ['USERPROFILE']}/bin/ccache/ccache.exe'

    proc = subprocess.run([ccache_bin, cc] + sys.argv)

    sys.exit(proc.returncode)
