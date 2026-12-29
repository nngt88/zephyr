# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

def test_ht_temperature_indication(rt2660_console):
    """Verify subscription, three indications and a stable BLE link."""
    rejected = (
        r"^Disconnected\b",
        r"^Subscribe failed\b",
        r"^Pairing cancelled:",
        r"^Indication fail$",
    )
    temperature = r"^Temperature [+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?C\.$"
    rt2660_console.require(
        [(0, r"^Connected$"), (1, r"^Connected: "), (1, r"^\[SUBSCRIBED\]$")]
        + [(0, r"^Indication success$"), (1, temperature)] * 3,
        reject=rejected,
    )
    rt2660_console.require_connected_scan(1)
    rt2660_console.watch(rejected)
