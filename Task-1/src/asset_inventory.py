import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from system_info import get_system_info
from network_info import get_network_info

def main():
    print("=" * 55)
    print("SECURE NETWORK ASSET INVENTORY SCANNER")
    print("=" * 55)

    system = get_system_info()
    network = get_network_info()

    report = []
    report.append("SECURE NETWORK ASSET INVENTORY REPORT")
    report.append(f"Scan Date: {datetime.now()}")
    report.append("\nSYSTEM INFORMATION")

    for key, value in system.items():
        report.append(f"{key}: {value}")

    report.append("\nNETWORK INFORMATION")

    for key, value in network.items():
        report.append(f"{key}: {value}")

    print("\n".join(report))

    os.makedirs("reports", exist_ok=True)

    report_path = os.path.join(
        "reports", "asset_inventory.txt"
    )

    with open(report_path, "w") as file:
        file.write("\n".join(report))

    print("\n" + "=" * 55)
    print("SCAN COMPLETED SUCCESSFULLY")
    print(f"Report saved: {report_path}")
    print("=" * 55)

if __name__ == "__main__":
    main()
