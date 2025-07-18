#include "main.h"

void HAL_TIM_PeriodElapsedCallback(TIM_HandleTypeDef *htim) {
    if (htim->Instance == TIM2) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
    }
}

void tim2_led_irq_init(void) {
    HAL_TIM_Base_Start_IT(&htim2);  // Assuming htim2 is defined in main.c
}
