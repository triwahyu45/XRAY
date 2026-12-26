"""Read-only BLE GATT discovery & notification logger (bleak)."""
import asyncio
from bleak import BleakClient, BleakScanner

TARGET_NAME = "MY_BLE_DEVICE"


async def main():
    device = await BleakScanner.find_device_by_name(TARGET_NAME, timeout=10.0)
    if not device:
        print(f"Device '{TARGET_NAME}' not found.")
        return
    async with BleakClient(device) as client:
        for svc in client.services:
            print(f"[SVC] {svc.uuid} ({svc.description})")
            for ch in svc.characteristics:
                print(f"  [CHR] {ch.uuid} props={ch.properties}")


if __name__ == "__main__":
    asyncio.run(main())
