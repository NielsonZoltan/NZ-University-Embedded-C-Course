#include "main.h"

void ll_led_toggle_example(void) {
    LL_GPIO_ResetOutputPin(GPIOA, LL_GPIO_PIN_5);

    while (1) {
        LL_GPIO_TogglePin(GPIOA, LL_GPIO_PIN_5);
        LL_mDelay(500); // Use LL_mDelay if SysTick is configured
    }
}
