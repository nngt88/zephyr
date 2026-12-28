/* main.c - Application main entry point */

/*
 * Copyright (c) 2015-2016 Intel Corporation
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#include <zephyr/types.h>
#include <stddef.h>
#include <zephyr/sys/printk.h>
#include <zephyr/ztest.h>

#include <zephyr/bluetooth/bluetooth.h>

ZTEST_SUITE(test_bluetooth_init, NULL, NULL, NULL, NULL, NULL);

ZTEST(test_bluetooth_init, test_init)
{
	int err = bt_enable(NULL);

	zassert_ok(err, "Bluetooth init failed (err %d)", err);
	zassert_true(bt_is_ready(), "Bluetooth is not ready after init");
}
