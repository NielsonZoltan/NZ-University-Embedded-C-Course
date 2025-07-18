#include "stm32l4xx.h"

void cmsis_led_toggle_example(void) {
    // Enable GPIOA clock
    RCC->AHB2ENR |= RCC_AHB2ENR_GPIOAEN;

    // Set PA5 to output
    GPIOA->MODER &= ~(3UL << (5 * 2));
    GPIOA->MODER |=  (1UL << (5 * 2));

    // Reset pin
    GPIOA->ODR &= ~(1UL << 5);

    while (1) {
        GPIOA->ODR ^= (1UL << 5);

        // crude delay
        for (volatile int i = 0; i < 800000; i++) {}
    }
}
