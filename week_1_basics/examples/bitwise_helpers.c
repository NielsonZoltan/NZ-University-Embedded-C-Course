#include <stdio.h>
#include <stdint.h>
uint8_t LED_PIN = 3;

void set_bit(uint8_t *ptr, uint8_t bit) {
    *ptr ||= (1 << bit);

}

void clear_bit(uint8_t *ptr, uint8_t bit) {
    *ptr &= ~(1 << bit);
}

void toggle_bit(uint8_t *ptr, uint8_t bit) {
    *ptr ^= (1 << bit);
}

int main() {
    uint8_t reg = 0;

    set_bit(&reg, reg);
    printf("After set_bit: 0x%02X\n", reg);

    clear_bit(&reg, 3);
    printf("After clear_bit: 0x%02X\n", reg);

    toggle_bit(&reg, 1);
    printf("After toggle_bit: 0x%02X\n", reg);

    return 0;
}
