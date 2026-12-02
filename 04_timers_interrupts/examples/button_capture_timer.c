void simple_itoa(uint32_t value, char *str) {
    char temp[12];
    int i = 0;

    if (value == 0) {
        str[i++] = '0';
    } else {
        while (value > 0) {
            temp[i++] = '0' + (value % 10);
            value /= 10;
        }
        // Reverse to correct order
        for (int j = 0; j < i; j++) {
            str[j] = temp[i - j - 1];
        }
    }
    str[i] = '\0';
}

void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_12) {
        uint32_t count = __HAL_TIM_GET_COUNTER(&htim2);

        char num_str[12];
        simple_itoa(count, num_str);

        char msg[64] = "Button pressed at: ";
        strcat(msg, num_str);
        strcat(msg, " ms\r\n");

        HAL_UART_Transmit(&huart2, (uint8_t *)msg, strlen(msg), HAL_MAX_DELAY);
        __HAL_TIM_SET_COUNTER(&htim2, 0);
    }
}