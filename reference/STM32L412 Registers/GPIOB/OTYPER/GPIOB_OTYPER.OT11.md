---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 8a007bfc78f9
---
# GPIOB_OTYPER.OT11

**Port x configuration bits (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOB_OTYPER]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_OTYPER_OT11`, `GPIO_OTYPER_OT11_Msk`, `GPIO_OTYPER_OT11_Pos` |

## In C
```c
GPIOB->OTYPER |= GPIO_OTYPER_OT11;    // set
GPIOB->OTYPER &= ~GPIO_OTYPER_OT11;   // clear
if (GPIOB->OTYPER & GPIO_OTYPER_OT11) { }  // test
```

## Related
- [[GPIOB_OTYPER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
