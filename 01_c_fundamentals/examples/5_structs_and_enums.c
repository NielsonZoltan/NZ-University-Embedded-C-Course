#include <stdio.h>

// Define a struct to hold pin configuration data
typedef struct {
    int pin;   // Pin number
    int mode;  // Pin mode: 0 = input, 1 = output
} PinConfig;

// Function to configure a pin based on the PinConfig struct
void configure_pin(PinConfig cfg) {
    if (cfg.mode == 0)
        printf("Pin %d set to INPUT mode\n", cfg.pin);
    else if (cfg.mode == 1)
        printf("Pin %d set to OUTPUT mode\n", cfg.pin);
    else
        printf("Pin %d set to UNKNOWN mode (%d)\n", cfg.pin, cfg.mode);
}

int main() {
    // Create a PinConfig for an LED on pin 13 set as output
    PinConfig led = { .pin = 13, .mode = 1 };   // output
    // Create a PinConfig for a button on pin 2 set as input
    PinConfig button = { .pin = 2, .mode = 0 }; // input

    // Configure the LED pin
    configure_pin(led);
    // Configure the button pin
    configure_pin(button);

    return 0; // Indicate successful program termination
}
