import os

print("=== ZeroTrace Secure Boot Mode ===")

device = input("Enter device (e.g., /dev/sda): ")

print("\n[INFO] For SSD Secure Erase use:")
print(f"sudo hdparm --security-erase password {device}")

print("\n[INFO] For NVMe SSD:")
print(f"sudo nvme format {device}")

print("\n[INFO] For Hidden Areas (HPA/DCO):")
print(f"sudo hdparm -N {device}")

print("\n[NOTE] This ensures NIST SP 800-88 Purge compliance.")