# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_l2cap_coc_payload(duts: list[DeviceAdapter]):
    """Receive a nonempty SDU on an L2CAP credit-based channel."""
    acceptor, _ = duts

    # Ignore output left over from before this flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    acceptor.readlines_until(regex=r"^L2CAP channel received [1-9]\d* bytes$", timeout=90)
