// Day 5: what structs, unions, and multi-byte values actually look like in memory.
// Build: gcc -Wall day_5_memory_layout.c -o day5
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>

// The compiler adds padding so each member sits on its natural alignment.
typedef struct {
    uint8_t  flag;   // 1 byte, then 3 bytes of padding so 'value' starts on a multiple of 4
    uint32_t value;  // 4 bytes
    uint8_t  id;     // 1 byte, then 3 bytes of padding so arrays of this struct stay aligned
} Padded;

// Same members, biggest first: less padding.
typedef struct {
    uint32_t value;
    uint8_t  flag;
    uint8_t  id;
} Reordered;

// packed: no padding at all. Matches a byte-for-byte wire format, but unaligned
// access is slower, and on some cores it faults. Use it with care.
typedef struct __attribute__((packed)) {
    uint8_t  flag;
    uint32_t value;
    uint8_t  id;
} Packed;

// A union: every member shares the SAME memory.
typedef union {
    uint32_t word;
    uint8_t  bytes[4];
} WordBytes;

int main(void)
{
    printf("sizeof Padded=%u Reordered=%u Packed=%u\n",
           (unsigned)sizeof(Padded), (unsigned)sizeof(Reordered),
           (unsigned)sizeof(Packed));                                          // PREDICT
    printf("offsetof(Padded, value)=%u\n", (unsigned)offsetof(Padded, value)); // PREDICT

    // Endianness: which byte of a uint32_t is stored first in memory?
    WordBytes wb = { .word = 0x11223344 };
    printf("bytes in memory: %02X %02X %02X %02X -> %s-endian\n",
           wb.bytes[0], wb.bytes[1], wb.bytes[2], wb.bytes[3],
           wb.bytes[0] == 0x44 ? "little" : "big");
    // x86 PCs and ARM Cortex-M (your STM32) are both little-endian.

    // Sensors usually send big-endian (most significant byte first). Build the value
    // with shifts: that works no matter what endianness the CPU is.
    uint8_t rx[2] = { 0x01, 0xF4 };                // e.g. two bytes from an I2C read
    uint16_t reading = ((uint16_t)rx[0] << 8) | rx[1];
    printf("sensor reading = %u\n", reading);      // PREDICT
    return 0;
}
