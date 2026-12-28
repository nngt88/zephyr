/*
 * Copyright (c) 2020 Nordic Semiconductor ASA
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#include <zephyr/bluetooth/bluetooth.h>

static uint8_t mfg_data[] = { 0xff, 0xff, 0x00 };

static const struct bt_data per_adv_ad[] = {
	BT_DATA(BT_DATA_MANUFACTURER_DATA, mfg_data, sizeof(mfg_data)),
};

static const struct bt_data test_per_adv_ad[] = {
	BT_DATA_BYTES(BT_DATA_MANUFACTURER_DATA,
		      0xff, 0xff, 0x52, 0x54, 0x26, 0x60),
};

static const struct bt_data ad[] = {
	BT_DATA(BT_DATA_NAME_COMPLETE, CONFIG_BT_DEVICE_NAME, sizeof(CONFIG_BT_DEVICE_NAME) - 1),
};

int main(void)
{
	const bool test_peer = IS_ENABLED(CONFIG_SAMPLE_PERIODIC_ADV_TEST_PEER);
	const struct bt_le_adv_param *param =
		test_peer ? BT_LE_EXT_ADV_NCONN_IDENTITY : BT_LE_EXT_ADV_NCONN;
	struct bt_le_ext_adv *adv;
	int err;

	printk("Starting Periodic Advertising Demo\n");

	/* Initialize the Bluetooth Subsystem */
	err = bt_enable(NULL);
	if (err) {
		printk("Bluetooth init failed (err %d)\n", err);
		return 0;
	}

	/* Use the identity address for the test peer across restarts. */
	err = bt_le_ext_adv_create(param, NULL, &adv);
	if (err) {
		printk("Failed to create advertising set (err %d)\n", err);
		return 0;
	}

	/* Set advertising data to have complete local name set */
	err = bt_le_ext_adv_set_data(adv, ad, ARRAY_SIZE(ad), NULL, 0);
	if (err) {
		printk("Failed to set advertising data (err %d)\n", err);
		return 0;
	}

	/* Set periodic advertising parameters */
	err = bt_le_per_adv_set_param(adv, BT_LE_PER_ADV_DEFAULT);
	if (err) {
		printk("Failed to set periodic advertising parameters"
		       " (err %d)\n", err);
		return 0;
	}

	if (test_peer) {
		err = bt_le_per_adv_set_data(adv, test_per_adv_ad,
					     ARRAY_SIZE(test_per_adv_ad));
		if (err) {
			printk("Test periodic data setup failed (err %d)\n",
			       err);
			return 0;
		}
	}

	/* Enable Periodic Advertising */
	err = bt_le_per_adv_start(adv);
	if (err) {
		printk("Failed to enable periodic advertising (err %d)\n", err);
		return 0;
	}

	while (true) {
		printk("Start Extended Advertising...");
		err = bt_le_ext_adv_start(adv, BT_LE_EXT_ADV_START_DEFAULT);
		if (err) {
			printk("Failed to start extended advertising "
			       "(err %d)\n", err);
			return 0;
		}
		printk("done.\n");

		if (test_peer) {
			struct bt_le_ext_adv_info info;

			err = bt_le_ext_adv_get_info(adv, &info);
			if (err) {
				printk("Advertiser info failed (%d)\n", err);
				return 0;
			}
			printk("Periodic test advertiser: %s SID %u\n",
			       bt_addr_le_str(info.addr), info.sid);
		}

		for (int i = 0; i < 3; i++) {
			k_sleep(K_SECONDS(10));

			if (test_peer) {
				continue;
			}

			mfg_data[2]++;

			printk("Set Periodic Advertising Data...");
			err = bt_le_per_adv_set_data(adv, per_adv_ad, ARRAY_SIZE(per_adv_ad));
			if (err) {
				printk("Failed (err %d)\n", err);
				return 0;
			}
			printk("done.\n");
		}

		k_sleep(K_SECONDS(10));

		printk("Stop Extended Advertising...");
		err = bt_le_ext_adv_stop(adv);
		if (err) {
			printk("Failed to stop extended advertising "
			       "(err %d)\n", err);
			return 0;
		}
		printk("done.\n");

		k_sleep(K_SECONDS(10));
	}
	return 0;
}
