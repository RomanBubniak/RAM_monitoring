import psutil
import time
import os
from RAM_monitorins import comparison, bytes2human
def load_check(some_variable, critical_limit, high_limit):
    if some_variable > critical_limit:
        cur_status = "CPU load is critically high! Please give your processor a break"
    elif some_variable > high_limit:
        cur_status = "CPU load is getting high, consider closing heavy apps or taking a short break"
    else:
        cur_status = "✅"
    return cur_status
print("enter your high and critical limits")
print("percent")
high_percent = comparison("high: ")
critical_percent = comparison("critical: ")
rendered = False
while True:
    if rendered:
        os.system("clear")
        rendered = False
    CPU_count = psutil.cpu_count(logical=True)
    print(f"Nº of CPU cores: {CPU_count}")
    CPU = psutil.cpu_percent(interval=1, percpu=False)
    CPU_freq = psutil.cpu_freq(percpu=False)
    freq_mhz = round(CPU_freq.current, 1)
    print(f"Current frequency: {freq_mhz} MHz")
    bytes2human(CPU, "percent", is_percent = True)
    load_check1 = load_check(CPU, critical_percent, high_percent)
    print(load_check1)
    time.sleep(2)
    rendered = True