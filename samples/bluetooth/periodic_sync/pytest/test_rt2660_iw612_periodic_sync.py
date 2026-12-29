# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

import re

from twister_harness import DeviceAdapter


PEER = r"^Periodic test advertiser: .+ SID \d+$"


def test_periodic_sync_payload(duts: list[DeviceAdapter]):
    """Receive a nonempty periodic report from the paired advertiser."""
    receiver, advertiser = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    ready = advertiser.readlines_until(regex=PEER, timeout=60)[-1]
    source = re.escape(ready.removeprefix("Periodic test advertiser: "))
    receiver.readlines_until(
        regex=rf"^PER_ADV_SYNC\[\d+\]: \[DEVICE\]: {source}, .*data length [1-9]\d*,",
        timeout=85,
    )
