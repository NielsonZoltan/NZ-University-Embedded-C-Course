// Day 3: strings are just char arrays that end in '\0'.
// Build: gcc -Wall day_3_strings_buffers.c -o day3
#include <stdio.h>
#include <string.h>
#include <stdint.h>

// sizeof on an array PARAMETER gives the pointer size, not the array size.
// Arrays "decay" to pointers when passed to a function, so always pass the length too.
// (gcc even warns about this one. Read the warning.)
// Note: %zu is the "proper" format for sizeof, but MinGW gcc on Windows complains
// about it, so these examples cast to unsigned and use %u.
void show_decay(char buf[])
{
    printf("inside function: sizeof(buf) = %u\n", (unsigned)sizeof(buf)); // PREDICT
}

// A line buffer like the one you'd fill from UART RX, one char at a time.
#define LINE_MAX 16
static char    s_line[LINE_MAX];
static uint8_t s_len = 0;

// Returns 1 when a complete line is ready in s_line.
int line_push(char c)
{
    if (c == '\n') {
        s_line[s_len] = '\0';   // terminate, so string functions know where it ends
        s_len = 0;
        return 1;
    }
    if (s_len < LINE_MAX - 1) { // leave room for the '\0'!
        s_line[s_len++] = c;
    }                           // else: drop the char instead of overflowing
    return 0;
}

int main(void)
{
    char name[] = "STM32";
    printf("sizeof(name)=%u strlen(name)=%u\n",
           (unsigned)sizeof(name), (unsigned)strlen(name));                    // PREDICT
    show_decay(name);

    // snprintf never writes past the size you give it, and always adds the '\0'.
    char out[8];
    int needed = snprintf(out, sizeof(out), "temp=%d", 12345);
    printf("out=\"%s\" (wanted %d chars, buffer fits %u)\n", out, needed, (unsigned)sizeof(out) - 1);
    // sprintf(out, "temp=%d", 12345); // <- would write 11 bytes into 8: buffer overflow

    const char *rx = "LED ON\nthis line is far too long for the buffer\n";
    for (const char *c = rx; *c != '\0'; c++) {
        if (line_push(*c)) {
            printf("line: \"%s\"\n", s_line);                                   // PREDICT
        }
    }

    // == on strings compares ADDRESSES, not contents. Use strcmp.
    char cmd[] = "LED ON";
    printf("strcmp says equal: %d\n", strcmp(cmd, "LED ON") == 0);
    // if (cmd == "LED ON")  <- compiles (with a warning) but is always false here
    return 0;
}
