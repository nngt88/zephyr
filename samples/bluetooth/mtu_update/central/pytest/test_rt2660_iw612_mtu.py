# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re


def test_att_mtu_and_notification(rt2660_console):
    """Verify the MTU exchange and a known notification payload."""
    rejected = (
        r"^Disconnected\b",
        r"^Subscribe failed\b",
        r"^mtu_exchange_cb: MTU exchange failed\b",
        r"^MTU notification payload mismatch\b",
    )
    mtu = r"^mtu_exchange_cb: MTU exchange successful \((\d+)\)$"
    rt2660_console.require(
        [
            (0, r"^Connected: "),
            (0, mtu),
            (0, r"^\[SUBSCRIBED\]$"),
            (0, r"^MTU notification payload verified \(100 bytes\)$"),
            (1, r"^MTU Test Update: notifications enabled$"),
        ],
        reject=rejected,
    )
    rt2660_console.require_connected_scan(0)
    size = next(int(match[1]) for line in rt2660_console.lines[0] if (match := re.match(mtu, line)))
    assert size >= 103, f"ATT MTU {size} cannot carry the expected 100-byte notification"
    # The sample stops its subscription after that notification; that is not an ACL disconnect.
    rt2660_console.watch(rejected)
