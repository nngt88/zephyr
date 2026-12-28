# SPDX-FileCopyrightText: Copyright The Zephyr Project Contributors
# SPDX-License-Identifier: Apache-2.0

from twister_harness import DeviceAdapter


def test_l2cap_coc_payload(duts: list[DeviceAdapter]):
    """Open a CoC on SPSM 0x0080 and verify the full SDU on the acceptor."""
    acceptor, initiator = duts

    # Ignore output from firmware that was running before the flash/reset.
    for dut in duts:
        dut.readlines_until(regex=r"\*\*\* Booting Zephyr OS build ", timeout=10)

    # Controller firmware download at boot can delay startup on either DUT.
    acceptor.readlines_until(regex=r"^Advertising successfully started$", timeout=60)
    initiator.readlines_until(regex=r"^Scanning started$", timeout=60)
    initiator.readlines_until(regex=r"^L2CAP channel connected$", timeout=20)
    acceptor.readlines_until(regex=r"^L2CAP channel connected$", timeout=20)
    initiator.readlines_until(regex=r"^Sent: Hello from client$", timeout=10)
    result = acceptor.readlines_until(regex=r"^L2CAP payload (verified|mismatch)$", timeout=10)
    assert result[-1] == "L2CAP payload verified"
