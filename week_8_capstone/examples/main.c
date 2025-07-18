#include "main.h"
#include "state_machine.h"

int main(void) {
    HAL_Init();
    SystemClock_Config();
    MX_GPIO_Init();
    MX_USART2_UART_Init();
    MX_ADC1_Init();
    MX_TIM2_Init();

    state_machine_init();

    while (1) {
        state_machine_run();
    }
}
