---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 1967d7c7d5d2
---
# GPIOA_OTYPER.OT12

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOA_OTYPER]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT12`, `GPIO_OTYPER_OT12_Msk`, `GPIO_OTYPER_OT12_Pos` |

## In C
```c
GPIOA->OTYPER |= GPIO_OTYPER_OT12;    // set
GPIOA->OTYPER &= ~GPIO_OTYPER_OT12;   // clear
if (GPIOA->OTYPER & GPIO_OTYPER_OT12) { }  // test
```

## Related
- [[GPIOA_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
