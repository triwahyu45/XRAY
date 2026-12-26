"""Read-only BLE GATT discovery, descriptor map & notification logger (bleak).

Usage:
  python -B ble_inspect_starter.py --name MY_BLE_DEVICE --listen-sec 10
Note: Passive read/notify only — never write arbitrary bytes to unknown characteristics.
"""
import argparse
import asyncio
import datetime as dt

try:
    from bleak import BleakClient, BleakScanner
except ImportError:
    BleakClient = None
    BleakScanner = None


def fmt_hex(data: bytes) -> str:
    return " ".join(f"{b:02X}" for b in data)


def on_notify(char_uuid: str, data: bytearray) -> None:
    ts = dt.datetime.now(dt.timezone.utc).strftime("%H:%M:%S.%f")[:-3]
    print(f"[{ts}] NOTIFY {char_uuid}: len={len(data)} hex={fmt_hex(bytes(data))}")


async def inspect_device(name: str, address: str | None, timeout: float, listen_sec: float) -> None:
    if BleakScanner is None or BleakClient is None:
        raise SystemExit("Install bleak first: pip install bleak")
    target = address or await BleakScanner.find_device_by_name(name, timeout=timeout)
    if not target:
        print(f"Device not found (name={name!r}, timeout={timeout}s).")
        return
    async with BleakClient(target, timeout=timeout) as client:
        print(f"Connected: {client.address}")
        notify_chars = []
        for svc in client.services:
            print(f"[SVC] {svc.uuid} ({svc.description})")
            for ch in svc.characteristics:
                print(f"  [CHR] {ch.uuid} props={ch.properties}")
                if "notify" in ch.properties or "indicate" in ch.properties:
                    notify_chars.append(ch.uuid)
        if listen_sec > 0 and notify_chars:
            for uuid in notify_chars:
                await client.start_notify(uuid, lambda _s, d, u=uuid: on_notify(u, d))
            print(f"Listening for {listen_sec:.1f}s on {len(notify_chars)} notify char(s)...")
            await asyncio.sleep(listen_sec)
            for uuid in notify_chars:
                await client.stop_notify(uuid)


def main() -> None:
    ap = argparse.ArgumentParser(description="Read-only BLE GATT inspector")
    ap.add_argument("--name", default="MY_BLE_DEVICE")
    ap.add_argument("--address", default=None)
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--listen-sec", type=float, default=0.0)
    args = ap.parse_args()
    asyncio.run(inspect_device(args.name, args.address, args.timeout, args.listen_sec))


if __name__ == "__main__":
    main()
