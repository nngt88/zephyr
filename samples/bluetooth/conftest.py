# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re
from collections import Counter
from time import monotonic

import pytest


class RT2660Console:
    """Collect post-reset events from both DUTs without assuming inter-console order."""

    def __init__(self, duts):
        self.duts = duts
        self.lines = [[], []]
        for dut in duts:
            dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    def events(self, timeout, reject=()):
        from twister_harness.exceptions import TwisterHarnessTimeoutException

        forbidden = [re.compile(pattern) for pattern in (*reject, r"\*\*\* Booting Zephyr OS build ")]
        deadline = monotonic() + timeout
        while monotonic() < deadline:
            for side, dut in enumerate(self.duts):
                remaining = deadline - monotonic()
                if remaining <= 0:
                    return
                try:
                    line = dut.readline(timeout=min(0.1, remaining))
                except TwisterHarnessTimeoutException:
                    continue
                assert not any(pattern.search(line) for pattern in forbidden), (
                    f"Unexpected event on DUT {side + 1}: {line}"
                )
                self.lines[side].append(line)
                yield side, line

    def require(self, events, *, timeout=95, reject=()):
        """Require a multiset of (DUT index, regex), in any order."""
        pending = Counter(events)
        for side, line in self.events(timeout, reject):
            for event in list(pending):
                if event[0] == side and re.search(event[1], line):
                    pending[event] -= 1
                    if not pending[event]:
                        del pending[event]
            if not pending:
                return
        pytest.fail(f"Missing console events (DUT index, regex): {dict(pending)}")

    def watch(self, reject, seconds=3):
        """Fail on a negative event during the post-success observation window."""
        for _ in self.events(seconds, reject):
            pass

    def require_connected_scan(self, side, addressed_event="Connected:"):
        """Find the selected peer in scan results without pinning its address or format."""
        addr = r"(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}"
        address = rf"(?:(?P<prefix>[PR]):)?(?P<addr>{addr})(?: \((?P<kind>public|random)\))?"

        def identity(match):
            kind = match["prefix"] or (match["kind"] or "")[:1].upper()
            return match["addr"].upper(), kind

        scanned = set()
        for line in self.lines[side]:
            if match := re.match(rf"^(?:\[DEVICE\]:|Device found:) {address}", line):
                scanned.add(identity(match))
            if match := re.match(rf"^{re.escape(addressed_event)} {address}", line):
                peer, kind = identity(match)
                assert any(a == peer and (not k or not kind or k == kind) for a, k in scanned), (
                    f"No scan result for selected peer: {line}"
                )
                return
        pytest.fail(f"No selected peer address on DUT {side + 1}")


@pytest.fixture
def rt2660_console(duts):
    return RT2660Console(duts)
