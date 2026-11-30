---
tags: [concept, c-library, group-library]
status: seed
---
# Retargeting printf

## The idea
Implementing _write (or __io_putchar) so printf output goes to a UART or SWO.

`printf` formats your text into characters, then hands them to the low-level `_write` syscall
([[newlib]]). On bare metal, `_write` does nothing until you tell it where characters go. The
smallest fix, in a CubeIDE project, is to supply `__io_putchar`, which the generated
`syscalls.c` calls for every character:

```c
/* main.c, inside USER CODE BEGIN 0 ... END 0 */
#include <stdio.h>

int __io_putchar(int ch)
{
    uint8_t c = (uint8_t)ch;
    HAL_UART_Transmit(&huart2, &c, 1, HAL_MAX_DELAY);
    return ch;
}
```

Or override `_write` directly to send the whole buffer in one call:

```c
int _write(int file, char *ptr, int len)
{
    (void)file;
    HAL_UART_Transmit(&huart2, (uint8_t *)ptr, (uint16_t)len, HAL_MAX_DELAY);
    return len;
}
```

## Why it matters
- `printf` debugging is the quickest way to see what firmware is doing.
- stdout is line-buffered: text may not appear until a `\n` arrives (or call `fflush(stdout)`, or
  `setvbuf(stdout, NULL, _IONBF, 0)` at start-up for no buffering).
- Serial terminals want `\r\n` for a new line.
- Blocking UART `printf` is slow (115200 baud is about 11.5 bytes per ms) and **must not be used
  inside an ISR**. For timing-critical code, write to a [[Ring Buffer]] and send from the main
  loop, or use SWO/ITM, which is much faster.

## In our designs
- On the NUCLEO-L412KB, USART2 is wired to the on-board ST-LINK, which shows up on your PC as a
  virtual COM port: open it at the baud rate CubeMX set (default 115200 8N1).
- Module 3 task 3 sends text with `HAL_UART_Transmit`; retargeting lets you use `printf` for the
  "send a formatted message" goal.
- Put the function between `USER CODE` markers or CubeMX will delete it on the next regenerate.

## Related
- [[Syscalls]]
- [[UART]]
- [[SWO]]
- [[C Standard Library - Index]]

## Check yourself
- Your `printf("x=%d", x)` shows nothing until much later. Why, and name two fixes.
- Why is calling `printf` from an interrupt handler a bad idea?
- Where does the generated `_write` send characters, and which function do you provide?

## My notes


## Sources
- `__io_putchar`/`_write`: STM32CubeIDE generated `Core/Src/syscalls.c`.
- stdout buffering: ISO/IEC 9899:2011 (C11) 7.21.3 paragraph 7; `setvbuf`: 7.21.5.6.
- NUCLEO-32 virtual COM port on USART2: UM1956 (STM32 Nucleo-32 boards user manual).
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
