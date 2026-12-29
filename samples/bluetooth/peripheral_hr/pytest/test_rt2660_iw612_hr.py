# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_heart_rate_notifications(duts: list[DeviceAdapter]):
    """Receive a decoded heart-rate notification."""
    _, central = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    central.readlines_until(regex=r"^HRS measurement: \d+$", timeout=90)
