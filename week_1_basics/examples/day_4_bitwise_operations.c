#include <stdio.h>
#include <stdint.h>
#define LED_PIN 3

void set_bit(uint8_t *reg, uint8_t bit) {
    *reg |= (1 << bit);
}

int main() {
    uint8_t reg = 0;

    set_bit(&reg, LED_PIN);
    printf("After set_bit: 0x%02X\n", reg);

    // Additional operations can be added here as needed
    // For example, clear_bit and toggle_bit can be called similarly

    return 0;
}