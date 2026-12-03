#!/usr/bin/env python3
"""
ble_decode.py — Evidence-first BLE TLV / framed packet decoder & encoder with roundtrip verification.

Zero external dependencies (Python 3.10+ stdlib).
Usage:
  python -B scripts/ble_decode.py --hex "aa0104deadbeef55"
  python -B scripts/ble_decode.py --self-test
"""

from __future__ import annotations

import argparse
import json
import struct


def decode_frame(raw: bytes) -> dict[str, object]:
    """Decode [0xAA magic][cmd:1B][len:1B][payload:lenB][crc8_xor:1B]."""
    if len(raw) < 4 or raw[0] != 0xAA:
        raise ValueError("Invalid frame header (expected 0xAA magic and >=4 bytes)")
    cmd, plen = struct.unpack_from("BB", raw, 1)
    if len(raw) != 3 + plen + 1:
        raise ValueError(f"Length mismatch: header says {plen}, actual payload is {len(raw) - 4}")
    payload = raw[3 : 3 + plen]
    crc = raw[-1]
    calc = 0
    for b in raw[:-1]:
        calc ^= b
    if crc != calc:
        raise ValueError(f"Checksum mismatch: got 0x{crc:02x}, expected 0x{calc:02x}")
    return {"cmd": cmd, "length": plen, "payload_hex": payload.hex(), "crc_ok": True}


def encode_frame(cmd: int, payload: bytes) -> bytes:
    header = struct.pack("BBB", 0xAA, cmd & 0xFF, len(payload) & 0xFF)
    body = header + payload
    crc = 0
    for b in body:
        crc ^= b
    return body + bytes([crc])


def run_self_test() -> int:
    sample = encode_frame(0x01, bytes.fromhex("deadbeef"))
    decoded = decode_frame(sample)
    reencoded = encode_frame(int(decoded["cmd"]), bytes.fromhex(str(decoded["payload_hex"])))
    ok = reencoded == sample
    print(json.dumps({"sample": sample.hex(), "decoded": decoded, "roundtrip_exact": ok}, indent=2))
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="BLE framed packet decoder/encoder with roundtrip proof")
    parser.add_argument("--self-test", action="store_true", help="Run decode -> encode == original_bytes check")
    parser.add_argument("--hex", default="", help="Hex string of BLE packet to decode")
    args = parser.parse_args()
    if args.self_test:
        return run_self_test()
    if args.hex:
        print(json.dumps(decode_frame(bytes.fromhex(args.hex.replace(" ", ""))), indent=2))
        return 0
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
