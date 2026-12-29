# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re

import pytest


def test_extended_advertising_restart(rt2660_console):
    """Verify the scan result and the full planned connection lifecycle twice."""
    connected = r"^Connected \(err 0x00\)$"
    sequences = [
        [
            r"^Extended advertising payload verified: test_ext_adv$",
            connected,
            r"^Disconnected, reason 0x13\b",
        ] * 2,
        [
            connected,
            r"^Disconnected, reason 0x16\b",
            r"^Disconnected state! Restarting advertising$",
        ] * 2,
    ]
    rejected = (
        r"^Remote disconnected early",
        r"^Failed to start extended advertising",
        r"^Connected \(err (?!0x00\))",
    )
    for side, line in rt2660_console.events(110, rejected):
        sequence = sequences[side]
        expected = sequence[0] if sequence else None
        if line.startswith("Disconnected, reason "):
            # The advertiser intentionally disconnects after five seconds on each link.
            assert expected and re.search(expected, line), f"Unexpected disconnect: {line}"
        if expected and re.search(expected, line):
            sequence.pop(0)
        if not any(sequences):
            return
    pytest.fail(f"Missing extended advertising lifecycle events: {sequences}")
