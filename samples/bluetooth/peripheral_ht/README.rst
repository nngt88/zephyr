.. zephyr:code-sample:: ble_peripheral_ht
   :name: Health Thermometer (Peripheral)
   :relevant-api: bt_bas bluetooth

   Expose a Health Thermometer (HT) GATT Service generating dummy temperature values.

Overview
********

Similar to the :zephyr:code-sample:`ble_peripheral` sample, except that this
application specifically exposes the HT (Health Thermometer) GATT Service.

On boards with a ``dht0`` Devicetree alias node, this sample uses this sensor to
return ambient temperature values. On Nordic nRF devices, it uses the built-in
TEMP peripheral to return die temperature values.  On other boards, it will
generate dummy temperature values.


Requirements
************

* BlueZ running on the host, or
* A board with Bluetooth LE support

Building and Running
********************

Build and flash the sample as follows, replacing ``<board>`` with your target board:

.. zephyr-app-commands::
   :zephyr-app: samples/bluetooth/peripheral_ht
   :board: <board>
   :goals: build flash
   :compact:

After flashing, use a Bluetooth scanner app (e.g. nRF Connect) to connect to the device
and enable indications on the Temperature Measurement characteristic to receive temperature
readings via the Health Thermometer (HT) service.

RT2660 + IW612 hardware test
============================

The Twister scenario ``sample.bluetooth.peripheral_ht.rt2660_iw612`` flashes
the peripheral and :zephyr:code-sample:`ble_central_ht` applications on two
``mimxrt2660_evk/mimxrt2663/cm85`` boards with the ``nxp_m2_2el_wifi_bt``
shield. On this board the peripheral has no configured temperature sensor.
The test checks the connected peer's scan result, both connections, the
subscription, and three decoded temperatures with three successful ATT
indication confirmations. It does not pin the temperature value or assume
a subscription-log order. It then watches for a disconnect or indication
failure for three seconds.

Place exactly two boards in an RF-isolated cell with no other BLE radios.
The central filters by service UUID, not by device identity, and the
peripheral accepts connections from any central. In the Twister hardware
map, assign both boards the same fixture parameter (for example
``rt2660_iw612_rf_isolated:cell-a``), and use a different parameter for each
cell. Configure both serial consoles to capture output from reset.
