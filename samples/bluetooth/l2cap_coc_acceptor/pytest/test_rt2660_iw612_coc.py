# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

def test_l2cap_coc_payload(rt2660_console):
    """Verify SPSM registration, channel setup and the received SDU."""
    rejected = (
        r"^Disconnected\b",
        r"^L2CAP channel disconnected$",
        r"^L2CAP server registration failed:",
        r"^L2CAP channel connection failed:",
        r"^L2CAP payload mismatch$",
    )
    rt2660_console.require(
        [
            (0, r"^L2CAP server registered, PSM 128$"),
            (0, r"^Connected$"),
            (0, r"^L2CAP channel connected$"),
            (0, r"^L2CAP payload verified$"),
            (1, r"^Connecting to "),
            (1, r"^Connected$"),
            (1, r"^L2CAP channel connected$"),
        ],
        reject=rejected,
    )
    rt2660_console.require_connected_scan(1, "Connecting to")
    rt2660_console.watch(rejected)
