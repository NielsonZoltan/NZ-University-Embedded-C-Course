#include "main.h"
#include <string.h>
#include <stdio.h>

extern SPI_HandleTypeDef hspi1;
extern UART_HandleTypeDef huart2;

uint8_t txByte = 0xAA;
uint8_t rxByte = 0;

void HAL_SPI_TxRxCpltCallback(SPI_HandleTypeDef *hspi) {
    if (hspi->Instance == SPI1) {
        char msg[32];
        snprintf(msg, sizeof(msg), "SPI RX (IT): 0x%02X\r\n", rxByte);
        HAL_UART_Transmit(&huart2, (uint8_t*)msg, strlen(msg), HAL_MAX_DELAY);
    }
}

void spi_interrupt_example(void) {
    while (1) {
        HAL_SPI_TransmitReceive_IT(&hspi1, &txByte, &rxByte, 1);
        HAL_Delay(500); // allow time for callback
    }
}
