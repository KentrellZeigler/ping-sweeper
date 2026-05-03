import subprocess
import datetime

network = input("Enter network base (e.g. 192.168.1): ")
start = int(input("Enter start of range (e.g. 1): "))
end = int(input("Enter end of range (e.g. 254): "))

print(f"\nScanning   {network}.{start} to {network}.{end} . . .")
print(f"Scan starting at: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

alive_hosts = []

for i in range(start, end + 1):
    ip = f"{network}.{i}"
    result = subprocess.run (
        ["ping", "-c", "1", "-W", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if result.returncode == 0:
        print(f"[ALIVE] {ip}")
        alive_hosts.append(ip)
    else:
        print(f"[NO RESPONSE] {ip}")

print(f"\n--- Scan Complete ---")
print(f"Network scanned: {network}.{start} to {network}.{end}")
print(f"Total hosts alive: {len(alive_hosts)}")

if alive_hosts:
    print(f"Alive hosts: {alive_hosts}")
else:
    print("No hosts responded in this range")

with open("Sweep_report.txt", "w") as report:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report.write("--- Network Ping Sweep Report ---\n")
    report.write(f"Generated: {now}\n")
    report.write(f"Network scanned: {network}.{start} to {network}.{end} \n\n")
    if alive_hosts:
        for hosts in alive_hosts:
            report.write(f"[ALIVE] {hosts}\n")
    else:
        report.write("No hosts responded\n")
    report.write(f"\nTotal alive hosts: {len(alive_hosts)}\n")
    report.write("--- Scan Complete ---\n")

print("Report saved to sweep_report.txt")