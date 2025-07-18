#ifndef MAIN_H
#define MAIN_H

#include "stm32l4xx_hal.h"
#include <stdint.h>

void SystemClock_Config(void);
void MX_GPIO_Init(void);
void MX_USART2_UART_Init(void);
void MX_ADC1_Init(void);
void MX_TIM2_Init(void);

extern UART_HandleTypeDef huart2;
extern ADC_HandleTypeDef hadc1;
extern TIM_HandleTypeDef htim2;

#endif
