# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_heart_rate_notifications(duts: list[DeviceAdapter]):
    """Receive three consecutive simulated heart-rate measurements over BLE."""
    peripheral, central = duts

    for dut in duts:
        dut.readlines_until(regex=r'\*\*\* Booting Zephyr OS build ', timeout=10)

    peripheral.readlines_until(regex=r'^Advertising successfully started$', timeout=60)
    central.readlines_until(regex=r'^Scanning successfully started$', timeout=60)
    central.readlines_until(regex=r'^\[SUBSCRIBED\]$', timeout=25)
    peripheral.readlines_until(regex=r'^HRS notification status changed: enabled$', timeout=10)

    measurements = []
    for _ in range(3):
        lines = central.readlines_until(
            regex=r'^HRS measurement(?: invalid|: [0-9]+)$', timeout=5
        )
        line = lines[-1]
        assert line.startswith('HRS measurement: '), line
        measurements.append(int(line.split(': ', 1)[1]))

    assert all(90 <= value < 160 for value in measurements), measurements
    assert measurements[1:] == [90 + (value - 89) % 70 for value in measurements[:-1]], measurements
