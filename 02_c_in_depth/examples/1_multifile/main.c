// main.c - uses the LED module only through led.h.
//
// Build (each .c file is compiled separately, then the linker joins them):
//   gcc -Wall main.c led.c -o blink
//
// Then break it on purpose and read each error:
//   gcc main.c -o blink               -> "undefined reference to led_init"
//                                        (LINKER error: led.c was never compiled in)
//   uncomment the s_toggles line below -> "'s_toggles' undeclared"
//                                        (COMPILER error: static hides it from this file)
//   add a second #include "led.h"      -> still compiles. Why? (look at led.h)
#include <stdio.h>
#include "led.h"

int main(void)
{
    led_init(3);
    for (int i = 0; i < 5; i++) {
        led_toggle();
        printf("LED state: %u\n", led_state);
    }
    printf("Toggled %lu times\n", (unsigned long)led_toggle_count());
    // printf("%lu\n", (unsigned long)s_toggles); // <- uncomment me
    return 0;
}
