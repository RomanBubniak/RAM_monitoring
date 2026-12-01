import psutil
import os
import time
from RAM_monitorins import bytes2human, comparison
def load_check(some_variable, critical_limit, high_limit):
    if some_variable > critical_limit:
        cur_status = "Critical disk usage, free up space immediately"
    elif some_variable > high_limit:
        cur_status = "High disk usage, consider freeing up space"
    else:
        cur_status = "✅"
    return cur_status
print("enter your high and critical limits")
print("percent")
high_percent = comparison("high: ")
critical_percent = comparison("critical: ")
while True:
    disk = psutil.disk_usage('/')
    bytes2human(disk.total, "total")
    bytes2human(disk.free, "free")
    bytes2human(disk.used, "used")
    bytes2human(disk.percent, "percent", is_percent = True)
    load_check1 = load_check(disk.percent, critical_percent, high_percent)
    print(load_check1)
    time.sleep(1)
    os.system("clear")