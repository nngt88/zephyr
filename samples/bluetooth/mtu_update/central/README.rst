RT2660 + IW612 two-board MTU test
=================================

The Twister scenario ``sample.bluetooth.central_mtu_update.rt2660_iw612``
uses two ``mimxrt2660_evk/mimxrt2663/cm85`` boards with the
``nxp_m2_2el_wifi_bt`` shield. Twister flashes the central on the primary DUT
and the build-only ``../peripheral`` application on the second DUT.

Put exactly two boards in an RF-isolated cell with no other BLE radios.
Assign both boards the same parameterized fixture in the Twister hardware map,
for example ``rt2660_iw612_rf_isolated:cell-a``. Use a distinct parameter for
each cell and do not use an unparameterized fixture. Twister matches the boards
by fixture parameter; the central selects a nearby connectable advertiser,
not a fixed Bluetooth address. Keep the two boards close enough for the
central's RSSI filter (at least -50 dBm) and capture both serial consoles from
reset.

Pytest checks that ATT MTU changes from 23 to 247 on the central, that the
peripheral reports TX and RX MTU 247, and that notifications are enabled. It
requires the central's receive callback to verify all 100 bytes: ``0x7f`` at
zero-based offset 13, ``0x55`` at offset 99, and zeros elsewhere. A successful
subscription or a length-only notification log is not enough to pass.
