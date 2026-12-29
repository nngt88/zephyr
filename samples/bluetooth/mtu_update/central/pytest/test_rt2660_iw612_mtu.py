# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_att_mtu_and_notification(duts: list[DeviceAdapter]):
    """Receive a notification larger than the default ATT payload limit."""
    central, _ = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    lines = central.readlines_until(
        regex=r"^MTU notification payload \w+ \([0-9]+ bytes\)$", timeout=90
    )
    size = int(lines[-1].rsplit("(", 1)[1].split()[0])
    assert size > 20, lines[-1]
