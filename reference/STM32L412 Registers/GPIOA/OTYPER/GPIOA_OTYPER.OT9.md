---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 3b8cf71c9cb3
---
# GPIOA_OTYPER.OT9

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOA_OTYPER]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT9`, `GPIO_OTYPER_OT9_Msk`, `GPIO_OTYPER_OT9_Pos` |

## In C
```c
GPIOA->OTYPER |= GPIO_OTYPER_OT9;    // set
GPIOA->OTYPER &= ~GPIO_OTYPER_OT9;   // clear
if (GPIOA->OTYPER & GPIO_OTYPER_OT9) { }  // test
```

## Related
- [[GPIOA_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
