# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_att_mtu_and_notification(duts: list[DeviceAdapter]):
    """Exchange ATT MTU 247 and receive the peripheral's exact 100-byte payload."""
    central, peripheral = duts

    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    central.readlines_until(regex=r"^Scanning successfully started$", timeout=60)
    central.readlines_until(regex=r"^mtu_exchange: Current MTU = 23$", timeout=30)
    central.readlines_until(regex=r"^mtu_exchange_cb: MTU exchange successful \(247\)$", timeout=15)
    central.readlines_until(regex=r"^\[SUBSCRIBED\]$", timeout=10)
    peripheral.readlines_until(regex=r"^Updated MTU: TX: 247 RX: 247 bytes$", timeout=10)
    peripheral.readlines_until(regex=r"^MTU Test Update: notifications enabled$", timeout=10)

    result = central.readlines_until(
        regex=r"^MTU notification payload (verified|mismatch) \(\d+ bytes\)$", timeout=10
    )
    assert result[-1] == "MTU notification payload verified (100 bytes)"
