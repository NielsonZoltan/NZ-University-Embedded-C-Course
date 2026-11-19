// Day 6: write a ring buffer yourself. This is THE structure for passing bytes
// from an interrupt (the producer) to the main loop (the consumer).
//
// Fill in the three TODO functions, then build and run:
//   gcc -Wall day_6_ring_buffer.c -o day6 && ./day6
// Every test prints PASS when you're done. No AI on this one: it's the check.
#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>

#define RB_SIZE 8  // holds RB_SIZE - 1 bytes: one slot stays empty so "full" != "empty"

typedef struct {
    uint8_t buf[RB_SIZE];
    volatile uint8_t head;  // next slot to WRITE (only the producer/ISR changes it)
    volatile uint8_t tail;  // next slot to READ  (only the consumer/main loop changes it)
} RingBuffer;

// TODO: return true if there is nothing to read.
bool rb_empty(const RingBuffer *rb)
{
    (void)rb;
    return true;
}

// TODO: add a byte. Return false (and change nothing) if the buffer is full.
// Hint: the slot after head is (head + 1) % RB_SIZE.
bool rb_put(RingBuffer *rb, uint8_t byte)
{
    (void)rb;
    (void)byte;
    return false;
}

// TODO: copy the oldest byte into *out and remove it. Return false if the buffer is empty.
bool rb_get(RingBuffer *rb, uint8_t *out)
{
    (void)rb;
    (void)out;
    return false;
}

// ---------------- tests: don't edit below this line ----------------
static int fails = 0;
#define CHECK(cond)                                                     \
    do {                                                                \
        if (cond) printf("PASS  %s\n", #cond);                          \
        else { printf("FAIL  %s (line %d)\n", #cond, __LINE__); fails++; } \
    } while (0)

int main(void)
{
    RingBuffer rb = {0};
    uint8_t v = 0;

    CHECK(rb_empty(&rb));
    CHECK(!rb_get(&rb, &v));

    CHECK(rb_put(&rb, 'A'));
    CHECK(!rb_empty(&rb));
    CHECK(rb_get(&rb, &v) && v == 'A');
    CHECK(rb_empty(&rb));

    int stored = 0;                       // try to over-fill it
    for (int i = 0; i < 20; i++) stored += rb_put(&rb, (uint8_t)i);
    CHECK(stored == RB_SIZE - 1);

    bool order_ok = true;                 // bytes come out in the order they went in
    for (int i = 0; i < RB_SIZE - 1; i++) order_ok &= rb_get(&rb, &v) && v == i;
    CHECK(order_ok);
    CHECK(rb_empty(&rb));

    bool wrap_ok = true;                  // still works after wrapping round many times
    for (int i = 0; i < 100; i++) wrap_ok &= rb_put(&rb, (uint8_t)i) && rb_get(&rb, &v) && v == i;
    CHECK(wrap_ok);

    if (fails) printf("\n%d test(s) failing\n", fails);
    else       printf("\nAll tests pass. Nice.\n");
    return fails != 0;
}
