#include "main.h"
#include <string.h>
#include <stdio.h>

extern SPI_HandleTypeDef hspi1;
extern UART_HandleTypeDef huart2;

void spi_loopback_example(void) {
    uint8_t txData[1] = {0x55};
    uint8_t rxData[1] = {0};

    while (1) {
        HAL_SPI_TransmitReceive(&hspi1, txData, rxData, 1, HAL_MAX_DELAY);
        char msg[32];
        snprintf(msg, sizeof(msg), "SPI RX: 0x%02X\r\n", rxData[0]);
        HAL_UART_Transmit(&huart2, (uint8_t*)msg, strlen(msg), HAL_MAX_DELAY);
        HAL_Delay(500);
    }
}
