#include <stdio.h>
#include <stdint.h>

#define LED_PIN 2 // Define which pin the LED is connected to

// Simple delay function to simulate time passing (not accurate timing)
void delay() {
    for (volatile int i = 0; i < 100000000; i++); // Busy-wait loop
}

int main() {
    uint8_t GPIO_ODR = 0; // Simulate an 8-bit Output Data Register for GPIO
    // Loop 10 times to toggle the LED so it's not an infinite loop
    for (volatile int i = 0; i < 10; i++) {
        GPIO_ODR ^= (1 << LED_PIN); // Toggle the LED pin using XOR
        // Print the current state of the LED (0 = off, 1 = on)
        printf("LED: %d\n", (GPIO_ODR >> LED_PIN) & 1);
        delay(); // Wait before toggling again
    }
}