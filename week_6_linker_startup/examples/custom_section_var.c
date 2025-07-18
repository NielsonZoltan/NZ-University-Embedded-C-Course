#include "main.h"

__attribute__((section(".my_section")))
uint32_t custom_data = 0x12345678;

void custom_section_var_example(void) {
    custom_data++;
    // Place a breakpoint here or inspect the .map file to verify location
}
