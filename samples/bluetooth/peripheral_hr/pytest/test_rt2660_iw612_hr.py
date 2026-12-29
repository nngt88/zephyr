# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

def test_heart_rate_notifications(rt2660_console):
    """Verify subscription and a valid Heart Rate Service measurement."""
    rejected = (
        r"^Disconnected\b",
        r"^Subscribe failed\b",
        r"^Pairing cancelled:",
        r"^HRS measurement invalid$",
    )
    rt2660_console.require(
        [
            (0, r"^Connected$"),
            (0, r"^HRS notification status changed: enabled$"),
            (1, r"^Connected: "),
            (1, r"^\[SUBSCRIBED\]$"),
            (1, r"^HRS measurement: \d+$"),
        ],
        reject=rejected,
    )
    rt2660_console.require_connected_scan(1)
    rt2660_console.watch(rejected)
