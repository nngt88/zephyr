/* main.c - Application main entry point */

/*
 * Copyright (c) 2023 Nordic Semiconductor ASA
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#include <stddef.h>
#include <stdint.h>
#include <string.h>

#include <zephyr/bluetooth/gatt.h>
#include <zephyr/sys/printk.h>

extern void run_central_sample(bt_gatt_notify_func_t cb);

static uint8_t verify_notification(struct bt_conn *conn,
				   struct bt_gatt_subscribe_params *params,
				   const void *data, uint16_t length)
{
	/* Match the peripheral sample, including the zero-filled bytes. */
	static const uint8_t expected[100] = {[13] = 0x7f, [99] = 0x55};
	bool match = length == sizeof(expected) &&
		     memcmp(data, expected, sizeof(expected)) == 0;

	printk("MTU notification payload %s (%u bytes)\n",
	       match ? "verified" : "mismatch", length);

	return BT_GATT_ITER_STOP;
}

int main(void)
{
	run_central_sample(IS_ENABLED(CONFIG_SAMPLE_MTU_UPDATE_VERIFY_PAYLOAD) ?
			   verify_notification : NULL);
	return 0;
}
