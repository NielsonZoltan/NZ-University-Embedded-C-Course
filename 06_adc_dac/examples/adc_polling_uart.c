#include "main.h"
#include <stdio.h>

extern ADC_HandleTypeDef hadc1;
extern UART_HandleTypeDef huart2;

void adc_polling_uart_example(void) {
    uint32_t adc_val = 0;
    char msg[64];

    while (1) {
        HAL_ADC_Start(&hadc1);
        if (HAL_ADC_PollForConversion(&hadc1, HAL_MAX_DELAY) == HAL_OK) {
            adc_val = HAL_ADC_GetValue(&hadc1);
            float voltage = (adc_val * 3.3f) / 4096.0f;  // one step is Vref / 4096
            snprintf(msg, sizeof(msg), "ADC: %lu (%.2f V)\r\n", adc_val, voltage);
            HAL_UART_Transmit(&huart2, (uint8_t *)msg, strlen(msg), HAL_MAX_DELAY);
        }
        HAL_Delay(500);
    }
}
