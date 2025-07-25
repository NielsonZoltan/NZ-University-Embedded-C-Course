#include <stdio.h>
#include <stdint.h>

// Sets the specified bit in the byte pointed to by ptr
void set_bit(uint8_t *ptr, uint8_t bit) {
    *ptr |= (1 << bit); // Use bitwise OR to set the bit
}

// Clears (sets to 0) the specified bit in the byte pointed to by ptr
void clear_bit(uint8_t *ptr, uint8_t bit) {
    *ptr &= ~(1 << bit); // Use bitwise AND with NOT to clear the bit
}

// Toggles (flips) the specified bit in the byte pointed to by ptr
void toggle_bit(uint8_t *ptr, uint8_t bit) {
    *ptr ^= (1 << bit); // Use bitwise XOR to toggle the bit
}

int main() {
    uint8_t reg = 0; // Initialize an 8-bit register to 0

    // Set the bit at position 0 in 'reg'
    set_bit(&reg, 3);
    printf("After set_bit: 0x%02X\n", reg);

    // Clear the bit at position 3 in 'reg'
    clear_bit(&reg, 3);
    printf("After clear_bit: 0x%02X\n", reg);

    // Toggle the bit at position 1 in 'reg'
    toggle_bit(&reg, 1);
    printf("After toggle_bit: 0x%02X\n", reg);

    return 0; // Indicate successful program termination
}
