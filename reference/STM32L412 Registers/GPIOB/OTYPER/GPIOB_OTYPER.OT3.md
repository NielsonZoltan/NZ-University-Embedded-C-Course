---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 55edcee14fdb
---
# GPIOB_OTYPER.OT3

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOB_OTYPER]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT3`, `GPIO_OTYPER_OT3_Msk`, `GPIO_OTYPER_OT3_Pos` |

## In C
```c
GPIOB->OTYPER |= GPIO_OTYPER_OT3;    // set
GPIOB->OTYPER &= ~GPIO_OTYPER_OT3;   // clear
if (GPIOB->OTYPER & GPIO_OTYPER_OT3) { }  // test
```

## Related
- [[GPIOB_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
