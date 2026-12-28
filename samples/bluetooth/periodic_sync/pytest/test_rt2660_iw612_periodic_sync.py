# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re
from time import monotonic

from twister_harness import DeviceAdapter

# AD length, Manufacturer Specific Data type, and all six manufacturer bytes.
EXPECTED_AD = bytes.fromhex("07 ff ff ff 52 54 26 60")
PEER = r"^Periodic test advertiser: (?P<addr>.+) SID (?P<sid>\d+)$"


def test_periodic_sync_payload(duts: list[DeviceAdapter]):
    """Establish sync to the flashed peer and receive its complete periodic AD."""
    receiver, advertiser = duts

    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    ready = advertiser.readlines_until(regex=PEER, timeout=60)[-1]
    peer = re.match(PEER, ready)
    source = re.escape(f"{peer['addr']} SID {peer['sid']}")
    events = (
        rf"^PER_ADV_SYNC\[(?P<index>\d+)\]: \[DEVICE\]: {source}"
        r"(?: (?P<synced>synced), Interval .+"
        r"| (?P<terminated>sync terminated)"
        r"|, tx_power -?\d+, RSSI -?\d+, CTE \d+, "
        r"data length (?P<length>\d+), data: *(?P<data>[0-9a-fA-F]*))$"
    )

    # The advertiser may be between extended advertising windows when scanning starts.
    # Keep one deadline across attempts, and discard reports until a sync is established.
    deadline = monotonic() + 85
    active_index = None
    while (remaining := deadline - monotonic()) > 0:
        line = receiver.readlines_until(regex=events, timeout=remaining)[-1]
        event = re.match(events, line)
        index = event['index']
        if event['synced']:
            active_index = index
        elif index == active_index:
            if event['terminated']:
                active_index = None
                continue

            assert int(event['length']) == len(EXPECTED_AD), line
            assert bytes.fromhex(event['data']) == EXPECTED_AD, line
            return

    raise AssertionError("No complete periodic advertising report from the synced peer")
