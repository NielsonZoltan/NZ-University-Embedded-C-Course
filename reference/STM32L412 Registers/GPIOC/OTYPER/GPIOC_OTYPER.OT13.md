---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: c30af2596dd5
---
# GPIOC_OTYPER.OT13

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOC_OTYPER]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT13`, `GPIO_OTYPER_OT13_Msk`, `GPIO_OTYPER_OT13_Pos` |

## In C
```c
GPIOC->OTYPER |= GPIO_OTYPER_OT13;    // set
GPIOC->OTYPER &= ~GPIO_OTYPER_OT13;   // clear
if (GPIOC->OTYPER & GPIO_OTYPER_OT13) { }  // test
```

## Related
- [[GPIOC_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
