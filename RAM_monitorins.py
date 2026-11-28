import psutil
import time
import os
def bytes2human (num_bytes, name):
    if num_bytes != RAM.percent:
        size = num_bytes / 1024 ** 3
        print(f"{name}: {size:.1f} GB")
        return float(size)
    else:
        print(f"{name}: {RAM.percent}%")
while True:
    RAM = psutil.virtual_memory()
    bytes2human(RAM.available, "available")
    bytes2human(RAM.total, "total")
    bytes2human(RAM.used, "used")
    bytes2human(RAM.percent, "percent")
    time.sleep(1)
    os.system("clear")