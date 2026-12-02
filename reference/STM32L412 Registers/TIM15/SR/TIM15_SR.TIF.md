---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 437c6ce471a0
---
# TIM15_SR.TIF

**Trigger interrupt flag**

| | |
|---|---|
| Register | [[TIM15_SR]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_TIF`, `TIM_SR_TIF_Msk`, `TIM_SR_TIF_Pos` |

## In C
```c
TIM15->SR |= TIM_SR_TIF;    // set
TIM15->SR &= ~TIM_SR_TIF;   // clear
if (TIM15->SR & TIM_SR_TIF) { }  // test
```

## Related
- [[TIM15_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
