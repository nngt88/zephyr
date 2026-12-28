RT2660 + IW612 two-board Extended Advertising test
==================================================

The Twister scenario ``sample.bluetooth.extended_advertising.scanner.rt2660_iw612``
uses two ``mimxrt2660_evk/mimxrt2663/cm85`` boards with the
``nxp_m2_2el_wifi_bt`` shield. Twister flashes the scanner on the primary DUT
and the build-only ``../advertiser`` application on the second DUT.

Put exactly two boards in an RF-isolated cell with no other BLE radios.
Assign both boards the same parameterized fixture in the Twister hardware map,
for example ``rt2660_iw612_rf_isolated:cell-a``. Use a distinct parameter for
each cell and do not use an unparameterized fixture. Twister matches the boards
by fixture parameter, not by Bluetooth address. The sample name in the
advertisement verifies payload content, not peer identity. Capture both serial
consoles from reset.

Pytest requires the scanner to receive a connectable extended advertising
report (not a legacy report or scan response) with exactly one Complete Local
Name AD element containing ``test_ext_adv``. It checks a successful connection
on both boards, the advertiser restart and scanner rescan after disconnect,
then a fresh matching report and another successful connection on both boards.
