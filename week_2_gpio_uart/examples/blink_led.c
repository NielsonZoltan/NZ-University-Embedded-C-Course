void blink_led_example(void) {
    while (1) {
        HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_3);
        HAL_Delay(500); // 500ms delay
    }
}