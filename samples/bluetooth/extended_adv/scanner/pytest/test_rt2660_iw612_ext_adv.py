# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_extended_advertising_restart(duts: list[DeviceAdapter]):
    """Connect and reconnect after receiving extended advertisements."""
    scanner, _ = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    connected = r"^Connected \(err 0x00\)$"
    scanner.readlines_until(regex=connected, timeout=65)
    scanner.readlines_until(regex=r"^Disconnected, reason ", timeout=15)
    scanner.readlines_until(regex=connected, timeout=25)
