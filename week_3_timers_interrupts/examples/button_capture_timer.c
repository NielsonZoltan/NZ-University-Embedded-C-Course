#include "main.h"
#include <stdio.h>

extern TIM_HandleTypeDef htim2;
extern UART_HandleTypeDef huart2;

void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_13) {
        uint32_t count = __HAL_TIM_GET_COUNTER(&htim2);
        char msg[64];
        snprintf(msg, sizeof(msg), "Button pressed at: %lu ms\r\n", count);
        HAL_UART_Transmit(&huart2, (uint8_t *)msg, strlen(msg), HAL_MAX_DELAY);
        __HAL_TIM_SET_COUNTER(&htim2, 0);
    }
}

void button_capture_timer_init(void) {
    HAL_TIM_Base_Start(&htim2);
}
