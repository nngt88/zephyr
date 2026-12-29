# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re
from itertools import chain

import pytest


def test_periodic_sync_payload(rt2660_console):
    """Verify scan, peer sync, payload and a stable sync to the same index."""
    peer = r"^Periodic test advertiser: (?P<addr>.+) SID (?P<sid>\d+)$"
    rt2660_console.require([(1, peer)], timeout=60)
    match = next(m for line in rt2660_console.lines[1] if (m := re.match(peer, line)))
    addr, sid = re.escape(match['addr']), match['sid']
    scan = rf"^\[DEVICE\]: {addr}, .*RT2660 IW612 Periodic Peer .*SID: {sid}$"
    peer_event = rf"\]: \[DEVICE\]: {addr} SID {sid}"
    established = r"^PER_ADV_SYNC\[(\d+)" + peer_event + r" synced,"
    scanned, active = False, None
    # The receiver can log the scan or sync before pytest reads the peer announcement.
    buffered = iter([(0, line) for line in rt2660_console.lines[0]])
    for side, line in chain(buffered, rt2660_console.events(85)):
        if side != 0:
            continue
        if re.search(scan, line):
            scanned = True
        if match := re.match(established, line):
            assert scanned, f"No scan result for synced periodic peer: {line}"
            active = r"^PER_ADV_SYNC\[" + match[1] + peer_event
        if active is None:
            continue
        terminated = active + r" sync terminated$"
        if re.search(terminated, line):
            active = None
            continue
        if match := re.match(active + r", .*data length (\d+), data: *(.*)$", line):
            assert int(match[1]) == 8 and match[2].lower() == "07ffffff52542660", line
            assert not any(re.search(terminated, event) for _, event in buffered), (
                "Periodic sync terminated after a valid report"
            )
            rt2660_console.watch((terminated,))
            return
    pytest.fail("No valid periodic report for the scanned peer and active sync index")
