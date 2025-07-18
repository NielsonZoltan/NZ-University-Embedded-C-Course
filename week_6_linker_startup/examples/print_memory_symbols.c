#include "main.h"
#include <stdio.h>

extern char _end;           // End of BSS/data
extern char __HeapLimit;    // Start of stack
extern char __StackTop;     // Top of stack

void print_memory_symbols_example(void) {
    char msg[128];
    snprintf(msg, sizeof(msg),
             "End of RAM: %p\r\nHeap Limit: %p\r\nStack Top: %p\r\n",
             &_end, &__HeapLimit, &__StackTop);
    HAL_UART_Transmit(&huart2, (uint8_t*)msg, strlen(msg), HAL_MAX_DELAY);
}
