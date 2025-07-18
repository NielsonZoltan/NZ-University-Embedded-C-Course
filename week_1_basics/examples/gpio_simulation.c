#include <stdio.h>
#include <stdint.h>

#define LED_PIN 2

void delay() {
    for (volatile int i = 0; i < 100000; i++);
}

int main() {
    uint8_t GPIO_ODR = 0;

    while (1) {
        GPIO_ODR ^= (1 << LED_PIN);
        printf("LED: %d\n", (GPIO_ODR >> LED_PIN) & 1);
        delay();
    }

    return 0;
}
