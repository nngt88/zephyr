.. zephyr:code-sample:: ble_peripheral_hr
   :name: Heart-rate Monitor (Peripheral)
   :relevant-api: bt_hrs bt_bas bluetooth

   Expose a Heart Rate (HR) GATT Service generating dummy heart-rate values.

Overview
********

Similar to the :zephyr:code-sample:`ble_peripheral` sample, except that this
application specifically exposes the HR (Heart Rate) GATT Service. Once a device
connects it will generate dummy heart-rate values.


Requirements
************

* BlueZ running on the host, or
* A board with Bluetooth LE support

Building and Running
********************

Building a minimal variant
--------------------------

.. zephyr-app-commands::
   :zephyr-app: samples/bluetooth/peripheral_hr
   :board: qemu_cortex_m3
   :goals: build
   :gen-args: -DCONF_FILE=prj_minimal.conf

Building a minimal variant for bbc_microbit
-------------------------------------------

.. zephyr-app-commands::
   :zephyr-app: samples/bluetooth/peripheral_hr
   :board: bbc_microbit
   :goals: build
   :gen-args: -DCONF_FILE=prj_minimal.conf -DEXTRA_CONF_FILE=overlay-bt_ll_sw_split-minimal.conf

RT2660 with IW612
-----------------

``sample.bluetooth.peripheral_hr.rt2660_iw612_startup`` requires one board
and checks advertising startup only. ``sample.bluetooth.peripheral_hr.rt2660_iw612``
requires two boards with the IW612 shield and distinct runner IDs and consoles.
Assign both boards the same hardware-map fixture parameter, for example
``rt2660_iw612_rf_isolated:cell-a``. Keep other Heart Rate advertisers and
clients out of that RF cell so the central connects to the intended peer.
The paired test checks the connected peer's scan result, both connections,
subscription and CCC enable, and one valid heart-rate measurement. It then
watches the link for three seconds without pinning a heart-rate value.
