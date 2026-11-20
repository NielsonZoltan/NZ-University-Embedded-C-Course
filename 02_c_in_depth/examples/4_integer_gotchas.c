// Exercise 4: integer gotchas. For EACH printf, write down your prediction, THEN run it.
// These bugs compile cleanly and then fail on the board.
// Build: gcc -Wall -Wextra 4_integer_gotchas.c -o ex4   (read the warnings too)
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    // 1. Integer promotion: maths on small types is done in int.
    uint8_t a = 200, b = 100;
    uint8_t sum8 = a + b;          // computed as int 300, then cut down to 8 bits when stored
    int     sum  = a + b;          // kept as int
    printf("1. sum8=%u sum=%d\n", sum8, sum);

    // 2. Signed vs unsigned comparison: the signed value is converted to unsigned.
    int      neg = -1;
    unsigned one = 1;
    printf("2. (-1 < 1u) is %d\n", neg < one);   // -1 becomes 4294967295

    // 3. Unsigned wraps around (well defined). Signed overflow is UNDEFINED behaviour.
    uint8_t u = 0;
    u--;
    printf("3. 0 - 1 as uint8_t = %u\n", u);

    // 4. Integer division truncates, so the order of operations matters.
    int pct  = 3 / 4 * 100;
    int pct2 = 3 * 100 / 4;
    printf("4. 3/4*100=%d  3*100/4=%d\n", pct, pct2);

    // 5. Casting to a smaller type keeps only the low bits.
    uint16_t big = 0x1234;
    uint8_t  low = (uint8_t)big;
    printf("5. (uint8_t)0x1234 = 0x%02X\n", low);

    // 6. The infinite loop: a uint8_t can never reach 256.
    // for (uint8_t i = 0; i < 256; i++) { }   // never ends. -Wextra warns about it.
    uint32_t count = 0;
    for (uint8_t i = 0; i < 255; i++) count++;
    printf("6. counted %lu\n", (unsigned long)count);

    // 7. Fixed point instead of float: work in millivolts, not volts.
    //    On a 32-bit MCU the product below fits easily; the classic bug is a
    //    16-bit intermediate. Simulate that with an explicit uint16_t:
    uint16_t raw = 2048;                              // 12-bit ADC reading
    uint32_t mv  = (uint32_t)raw * 3300 / 4095;       // widen BEFORE multiplying
    uint16_t product16 = (uint16_t)(raw * 3300);      // 6,758,400 doesn't fit in 16 bits
    uint16_t bad = product16 / 4095;
    printf("7. mv=%lu  wrong=%u\n", (unsigned long)mv, bad);
    return 0;
}
