#include "state_machine.h"
#include "main.h"

typedef enum {
    STATE_IDLE,
    STATE_ACTIVE,
    STATE_ERROR
} app_state_t;

static app_state_t current_state = STATE_IDLE;

void state_machine_init(void) {
    current_state = STATE_IDLE;
    HAL_UART_Transmit(&huart2, (uint8_t *)"System Initialized\r\n", 21, HAL_MAX_DELAY);
}

void state_machine_run(void) {
    switch (current_state) {
        case STATE_IDLE:
            HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, GPIO_PIN_RESET);
            current_state = STATE_ACTIVE;
            break;

        case STATE_ACTIVE:
            HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
            HAL_Delay(500);
            break;

        case STATE_ERROR:
        default:
            break;
    }
}
