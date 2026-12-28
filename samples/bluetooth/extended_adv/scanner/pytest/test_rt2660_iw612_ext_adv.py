# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_extended_advertising_restart(duts: list[DeviceAdapter]):
    """Verify the extended advertising payload before and after the peer restarts."""
    scanner, advertiser = duts

    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    advertiser.readlines_until(regex=r"^Starting Extended Advertising$", timeout=60)
    payload = r"^Extended advertising payload verified: test_ext_adv$"
    connected = r"^Connected \(err 0x00\)$"
    scanner.readlines_until(regex=payload, timeout=60)
    scanner.readlines_until(regex=connected, timeout=10)
    advertiser.readlines_until(regex=connected, timeout=10)

    advertiser.readlines_until(regex=r"^Disconnected state! Restarting advertising$", timeout=15)
    advertiser.readlines_until(regex=r"^Starting Extended Advertising$", timeout=10)
    scanner.readlines_until(regex=r"^Disconnected, cooldown for 5 seconds!$", timeout=10)
    scanner.readlines_until(regex=r"^Starting to scan for extended adv$", timeout=10)
    scanner.readlines_until(regex=payload, timeout=10)
    scanner.readlines_until(regex=connected, timeout=10)
    advertiser.readlines_until(regex=connected, timeout=10)
