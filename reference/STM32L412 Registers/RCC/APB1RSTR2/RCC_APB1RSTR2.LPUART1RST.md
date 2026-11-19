---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: e5a510c73af8
---
# RCC_APB1RSTR2.LPUART1RST

**Low-power UART 1 reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR2_LPUART1RST`, `RCC_APB1RSTR2_LPUART1RST_Msk`, `RCC_APB1RSTR2_LPUART1RST_Pos` |

## In C
```c
RCC->APB1RSTR2 |= RCC_APB1RSTR2_LPUART1RST;    // set
RCC->APB1RSTR2 &= ~RCC_APB1RSTR2_LPUART1RST;   // clear
if (RCC->APB1RSTR2 & RCC_APB1RSTR2_LPUART1RST) { }  // test
```

## Related
- [[RCC_APB1RSTR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
