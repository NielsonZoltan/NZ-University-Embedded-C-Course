// led.h - the PUBLIC interface of the LED module.
// Other files #include this to learn what led.c offers.
#ifndef LED_H   // Include guard: if LED_H is already defined, skip this whole file.
#define LED_H   // Without it, including led.h twice would declare everything twice.

#include <stdint.h>

// Declarations only: "these exist somewhere". No code, no storage.
void led_init(uint8_t pin);
void led_toggle(void);
uint32_t led_toggle_count(void);

extern uint8_t led_state; // extern = "this variable is DEFINED in some .c file"

#endif // LED_H
