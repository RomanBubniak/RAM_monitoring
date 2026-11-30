import psutil
import time 
import os
from RAM_monitorins import bytes2human, load_check, comparison
print("enter your high and critical limits")
print("percent")
high_percent = comparison("high: ")
critical_percent = comparison("critical: ")
while True:
    SWAP = psutil.swap_memory()
    bytes2human(SWAP.total, "total")
    bytes2human(SWAP.free, "free")
    bytes2human(SWAP.used, "used")
    bytes2human(SWAP.percent, "percent", is_percent = True)
    load_check1 = load_check(SWAP.percent, critical_percent, high_percent)
    print(load_check1)
    time.sleep(1)
    os.system("clear")