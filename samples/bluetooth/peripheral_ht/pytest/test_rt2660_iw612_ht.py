# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_ht_temperature_indication(duts: list[DeviceAdapter]):
    """Receive a temperature indication and an ATT confirmation."""
    peripheral, central = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    central.readlines_until(regex=r"^Temperature [+-]?\d+(?:\.\d+)?C\.$", timeout=90)
    peripheral.readlines_until(regex=r"^Indication success$", timeout=15)
