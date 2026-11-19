---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 806a39e66304
---
# GPIOB_OTYPER.OT6

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOB_OTYPER]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT6`, `GPIO_OTYPER_OT6_Msk`, `GPIO_OTYPER_OT6_Pos` |

## In C
```c
GPIOB->OTYPER |= GPIO_OTYPER_OT6;    // set
GPIOB->OTYPER &= ~GPIO_OTYPER_OT6;   // clear
if (GPIOB->OTYPER & GPIO_OTYPER_OT6) { }  // test
```

## Related
- [[GPIOB_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
