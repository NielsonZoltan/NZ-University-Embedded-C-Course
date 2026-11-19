---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 8632b43be15a
---
# GPIOC_OTYPER.OT14

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOC_OTYPER]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT14`, `GPIO_OTYPER_OT14_Msk`, `GPIO_OTYPER_OT14_Pos` |

## In C
```c
GPIOC->OTYPER |= GPIO_OTYPER_OT14;    // set
GPIOC->OTYPER &= ~GPIO_OTYPER_OT14;   // clear
if (GPIOC->OTYPER & GPIO_OTYPER_OT14) { }  // test
```

## Related
- [[GPIOC_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
