---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 82e71b425bd8
---
# GPIOA_OTYPER.OT15

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOA_OTYPER]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT15`, `GPIO_OTYPER_OT15_Msk`, `GPIO_OTYPER_OT15_Pos` |

## In C
```c
GPIOA->OTYPER |= GPIO_OTYPER_OT15;    // set
GPIOA->OTYPER &= ~GPIO_OTYPER_OT15;   // clear
if (GPIOA->OTYPER & GPIO_OTYPER_OT15) { }  // test
```

## Related
- [[GPIOA_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
