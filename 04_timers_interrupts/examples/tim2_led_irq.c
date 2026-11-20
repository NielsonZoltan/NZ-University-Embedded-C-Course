void HAL_TIM_PeriodElapsedCallback(TIM_HandleTypeDef *htim) {
    if (htim->Instance == TIM2) {
        HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_3);
    }
}

HAL_TIM_Base_Start_IT(&htim2);  // Assuming htim2 is defined in main.c