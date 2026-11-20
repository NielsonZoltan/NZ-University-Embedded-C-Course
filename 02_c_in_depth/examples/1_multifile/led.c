// led.c - the PRIVATE implementation of the LED module.
#include <stdio.h>
#include "led.h" // Include your own header so the compiler checks they match.

uint8_t led_state = 0;               // DEFINITION: the storage for the extern in led.h

static uint8_t  s_pin = 0;           // static at file scope: private to led.c
static uint32_t s_toggles = 0;       // main.c cannot see or touch these

void led_init(uint8_t pin)
{
    s_pin = pin;
    led_state = 0;
    printf("LED on pin %u initialised\n", s_pin);
}

void led_toggle(void)
{
    led_state ^= 1;
    s_toggles++;
}

uint32_t led_toggle_count(void)
{
    return s_toggles; // Getter: the only way to read the private counter
}
