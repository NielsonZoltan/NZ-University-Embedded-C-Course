---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 7c53d87da669
---
# GPIOA_OTYPER.OT8

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOA_OTYPER]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT8`, `GPIO_OTYPER_OT8_Msk`, `GPIO_OTYPER_OT8_Pos` |

## In C
```c
GPIOA->OTYPER |= GPIO_OTYPER_OT8;    // set
GPIOA->OTYPER &= ~GPIO_OTYPER_OT8;   // clear
if (GPIOA->OTYPER & GPIO_OTYPER_OT8) { }  // test
```

## Related
- [[GPIOA_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
