# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_ht_temperature_indication(duts: list[DeviceAdapter]):
    """Verify the first temperature indication on the central and its ATT confirmation."""
    peripheral, central = duts

    # Ignore output from firmware that was running before the flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    # RT2660 has no temperature sensor configured; the first simulated value is 21 C.
    peripheral.readlines_until(regex=r"^no temperature device; using simulated data$", timeout=60)
    central.readlines_until(regex=r"^Scanning successfully started$", timeout=60)
    central.readlines_until(regex=r"^\[SUBSCRIBED\]$", timeout=20)

    sent = peripheral.readlines_until(regex=r"^temperature is ", timeout=10)
    assert sent[-1] == "temperature is 21C"
    received = central.readlines_until(regex=r"^Temperature ", timeout=10)
    assert received[-1] == "Temperature 21C."

    # Do not let a later indication's confirmation mask a failure for the first one.
    result = peripheral.readlines_until(
        regex=r"^(Indication (success|fail)$|temperature is )", timeout=10
    )
    assert result[-1] == "Indication success"
