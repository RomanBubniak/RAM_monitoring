import psutil
import time
import os
def bytes2human (num_bytes, name, is_percent = False):
    if is_percent:
        print(f"{name}: {num_bytes:.2f}%")
        return float(num_bytes)
    size = num_bytes / 1024 ** 3
    print(f"{name}: {size:.1f} GB")
    return float(size)
def comparison (promt):
    while True:
        raw = input(promt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("enter a valid number, for exemple 80, 80.8")
def load_check(some_variable, critical_limit, high_limit):
    if some_variable > critical_limit:
        cur_status = "critical threshold reached stop heavy tasks immediately"
    elif some_variable > high_limit:
        cur_status = "High usage detected consider reducing load"
    else:
        cur_status = "✅"
    return cur_status
if __name__ == "__main__":
    
    print("enter your high and critical limits")
    print("percent")
    high_percent = comparison("high: ")
    critical_percent = comparison("critical: ")

    while True:
        RAM = psutil.virtual_memory()
        bytes2human(RAM.total, "total")
        bytes2human(RAM.available, "available")
        bytes2human(RAM.used, "used")
        bytes2human(RAM.percent, "percent", is_percent = True)
        load_check1 = load_check(RAM.percent, critical_percent, high_percent)
        print(load_check1)
        time.sleep(1)
        os.system("clear")