
import shutil
import psutil

def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)

    return total_gb, used_gb, free_gb

def get_ram_info():
    ram = psutil.virtual_memory()

    total_ram = ram.total / (1024 ** 3)
    used_ram = ram.used / (1024 ** 3)
    available_ram = ram.available / (1024 ** 3)

    return total_ram, used_ram, available_ram

def get_cpu_info():
    cpu_usage = psutil.cpu_percent(interval=1)

    return cpu_usage

def get_battery_info():
    battery = psutil.sensors_battery()

    if battery is None:
        return None, None

    battery_percent = battery.percent
    power_plugged = battery.power_plugged

    return battery_percent, power_plugged

import datetime

def get_system_uptime():
    boot_time = psutil.boot_time()
    current_time = datetime.datetime.now().timestamp()

    uptime_seconds = current_time - boot_time

    hours = int(uptime_seconds // 3600)
    minutes = int((uptime_seconds % 3600) // 60)

    return hours, minutes

import socket

def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return "Connected"
    except OSError:
        return "Not Connected"

total, used, free = disk_usage("C:/")
total_ram, used_ram, available_ram = get_ram_info()
cpu_usage = get_cpu_info()
battery_percent, power_plugged = get_battery_info()
hours, minutes = get_system_uptime()
internet_status = check_internet()

print("SYSTEM HEALTH REPORT")
print("--------------------")
print("Total Space:", round(total, 2), "GB")
print("Used Space:", round(used, 2), "GB")
print("Free Space:", round(free, 2), "GB")

usage_percent = (used / total) * 100

print("Disk Usage:", round(usage_percent, 2), "%")

bar_length = 20
filled = int(bar_length * used / total)

bar = "█" * filled + "-" * (bar_length - filled)

print("Disk Status:", bar)

if usage_percent < 70:
    print("System Health: Healthy")

elif usage_percent < 90:
    print("System Health: Moderate")

else:
    print("System Health: Critical")

print("\nSTORAGE STATUS")

if free < 10:
    print("WARNING: Low Disk Space!")
    print("Please free up some storage.")
else:
    print("Storage is sufficient.")


import os
import datetime
import platform
import sys

python_version = sys.version.split()[0]

def folder_size(path):
    total_size = 0

    for root, folders, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            size = os.path.getsize(file_path)

            total_size = total_size + size

    return total_size

def count_files_by_extension(path):
    extension_counts = {}

    for root, folders, files in os.walk(path):
        for file in files:
            extension = os.path.splitext(file)[1].lower()

            if extension:
                extension_counts[extension] = extension_counts.get(extension, 0) + 1

    return extension_counts


folder = input("Enter folder path: ")
extension_counts = count_files_by_extension(folder)

if os.path.exists(folder):
    size = folder_size(folder)

    size_mb = size / (1024 ** 2)

    print("Total Folder Size:", round(size_mb, 2), "MB")




else:
    print("Folder does not exist!")


def largest_files(path):


    file_list = []

    for root, folders, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                size = os.path.getsize(file_path)
                file_list.append((file, size))

            except OSError:
                continue


    file_list.sort(key=lambda x: x[1], reverse=True)

    return file_list[:5]


print("\nTop 5 Largest Files:")

result = largest_files(folder)

for file, size in result:
    size_kb= size / 1024
    print(file, "-", round(size_kb,2), "KB")

now = datetime.datetime.now()
computer_name = os.environ.get("COMPUTERNAME")
os_name = platform.system()

with open("system_report.txt", "w") as file:
    file.write("SYSTEM HEALTH REPORT\n")
    file.write(f"Computer Name: {computer_name}\n")
    file.write(f"Operating System: {os_name}\n")
    file.write(f"Python Version: {python_version}\n")
    file.write(f"Total RAM: {total_ram:.2f} GB\n")
    file.write(f"Used RAM: {used_ram:.2f} GB\n")
    file.write(f"Available RAM: {available_ram:.2f} GB\n")
    file.write(f"CPU Usage: {cpu_usage}%\n")
    if battery_percent is not None:
       file.write(f"Battery Percentage: {battery_percent}%\n")
       status = "Plugged In" if power_plugged else "On Battery"
       file.write(f"Power Status: {status}\n")
    else:
       file.write("Battery Information: Not Available\n")
    file.write(f"System Uptime: {hours} Hours and {minutes} Minutes\n")
    file.write(f"Internet Status: {internet_status}\n")
    file.write("\nFile Extension Summary:\n")
    for extension, count in extension_counts.items():
       file.write(f"{extension}: {count} files\n")
    file.write(f"Date & Time: {now}\n")
    file.write("-------------------\n")
    file.write(f"Total Space: {round(total, 2)} GB\n")
    file.write(f"Used Space: {round(used, 2)} GB\n")
    file.write(f"Free Space: {round(free, 2)} GB\n")
    file.write(f"Disk Usage: {round(usage_percent, 2)}%\n")

print("System report saved successfully!")
