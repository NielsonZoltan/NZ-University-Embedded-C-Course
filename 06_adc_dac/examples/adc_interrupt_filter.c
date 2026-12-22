#include "main.h"
#include <stdio.h>
#include <string.h>

extern ADC_HandleTypeDef hadc1;
extern UART_HandleTypeDef huart2;

#define BUFFER_SIZE 8
uint16_t adc_buffer[BUFFER_SIZE];
uint8_t buffer_index = 0;

void HAL_ADC_ConvCpltCallback(ADC_HandleTypeDef* hadc) {
    if (hadc->Instance == ADC1) {
        adc_buffer[buffer_index++] = HAL_ADC_GetValue(hadc);
        if (buffer_index >= BUFFER_SIZE) {
            buffer_index = 0;

            uint32_t sum = 0;
            for (int i = 0; i < BUFFER_SIZE; i++) {
                sum += adc_buffer[i];
            }
            float avg = sum / (float)BUFFER_SIZE;
            float voltage = (avg * 3.3f) / 4096.0f;  // one step is Vref / 4096
            char msg[64];
            snprintf(msg, sizeof(msg), "ADC Filtered Avg: %.2f V\r\n", voltage);
            HAL_UART_Transmit(&huart2, (uint8_t *)msg, strlen(msg), HAL_MAX_DELAY);
        }
    }
}

void adc_interrupt_filter_example(void) {
    HAL_ADC_Start_IT(&hadc1);
}
