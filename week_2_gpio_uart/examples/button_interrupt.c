void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_12) {
        HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_3);
    }
}