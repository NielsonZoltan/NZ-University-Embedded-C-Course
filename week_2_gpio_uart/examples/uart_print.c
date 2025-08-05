char msg[] = "Hello STM32!\r\n";

HAL_UART_Transmit(&huart2, (uint8_t*)msg, sizeof(msg) - 1, HAL_MAX_DELAY);
HAL_Delay(1000);