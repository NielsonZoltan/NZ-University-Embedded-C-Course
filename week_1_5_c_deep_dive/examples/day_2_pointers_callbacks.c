// Day 2: pass-by-value, pointers to change things, const placement, function pointers.
// Build: gcc -Wall day_2_pointers_callbacks.c -o day2
// Write down your answer at every PREDICT before running.
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>

// --- Pass by value: the function gets a COPY ---
void try_to_change(int x) { x = 99; }
void really_change(int *x) { *x = 99; }

// --- Pointer to pointer: change WHICH thing a pointer points at ---
void point_at_b(int **pp, int *b) { *pp = b; }

// --- BUG: returning the address of a local ---
// The local lives in this function's stack frame, which is gone after it returns.
// gcc warns "function returns address of local variable". Never do this.
// int *broken(void) { int local = 5; return &local; }

// --- const placement: read the declaration right to left ---
void const_demo(void)
{
    uint8_t a = 1, b = 2;
    const uint8_t *p1 = &a;  // "p1 is a pointer to a const uint8": can't change *p1, can move p1
    uint8_t *const p2 = &a;  // "p2 is a const pointer to a uint8": can change *p2, can't move p2
    p1 = &b;                 // OK
    *p2 = 7;                 // OK
    // *p1 = 3;              // error: assignment of read-only location
    // p2 = &b;              // error: assignment of read-only variable
    printf("const: *p1=%u a=%u\n", *p1, a);                // PREDICT
}

// --- Function pointers and callbacks (this is how HAL callbacks work) ---
typedef void (*button_cb_t)(uint8_t pin);  // type: pointer to a function(uint8_t) returning void

static button_cb_t s_callback = NULL;      // the registered callback

void button_register(button_cb_t cb) { s_callback = cb; }

void fake_button_isr(uint8_t pin)          // pretend the hardware calls this
{
    if (s_callback != NULL) {              // always check before calling
        s_callback(pin);
    }
}

void on_press(uint8_t pin) { printf("callback: button on pin %u pressed\n", pin); }

int main(void)
{
    int v = 1;
    try_to_change(v);
    printf("after try_to_change: %d\n", v);    // PREDICT
    really_change(&v);
    printf("after really_change: %d\n", v);    // PREDICT

    int a = 10, b = 20;
    int *p = &a;
    point_at_b(&p, &b);
    printf("p now points at value %d\n", *p);  // PREDICT

    const_demo();

    fake_button_isr(4);       // nothing registered yet: prints nothing
    button_register(on_press);
    fake_button_isr(4);
    return 0;
}
