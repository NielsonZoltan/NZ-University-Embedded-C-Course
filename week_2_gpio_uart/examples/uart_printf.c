#include "main.h"
#include <stdio.h>

extern UART_HandleTypeDef huart2;

int __io_putchar(int ch) {
    HAL_UART_Transmit(&huart2, (uint8_t *)&ch, 1, HAL_MAX_DELAY);
    return ch;
}

void uart_printf_example(void) {
    while (1) {
        printf("Hello from STM32 over UART!\r\n");
        HAL_Delay(1000);
    }
}
