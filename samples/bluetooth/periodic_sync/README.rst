.. zephyr:code-sample:: ble_periodic_adv_sync
   :name: Periodic Advertising Synchronization
   :relevant-api: bt_gap bluetooth

   Use Bluetooth LE Periodic Advertising Synchronization functionality.

Overview
********

A simple application demonstrating the Bluetooth LE Periodic Advertising Synchronization
functionality.

Requirements
************

* A board with Bluetooth LE support

Building and Running
********************

Build and flash the sample as follows, replacing ``<board>`` with your target board:

.. zephyr-app-commands::
   :zephyr-app: samples/bluetooth/periodic_sync
   :board: <board>
   :goals: build flash
   :compact:

After flashing, the device will scan for periodic advertisers and establish a
periodic advertising synchronization.

Use the :zephyr:code-sample:`ble_periodic_adv` sample on a second board to start
periodic advertising, to which this device will synchronize.

RT2660 + IW612 two-board test
*****************************

The Twister scenario ``sample.bluetooth.periodic_sync.rt2660_iw612`` uses two
``mimxrt2660_evk/mimxrt2663/cm85`` boards with the ``nxp_m2_2el_wifi_bt``
shield. Both hardware-map entries must provide the ``rt2660_iw612_rf_isolated``
fixture. Twister flashes ``sample.bluetooth.periodic_adv.rt2660_iw612_peer``
on the second board via ``required_devices``.

The smoke test requires a nonempty periodic receive report from the paired
advertiser address and SID. It allows time for the next advertising window
and does not require exact payload bytes or intermediate sync logs.
