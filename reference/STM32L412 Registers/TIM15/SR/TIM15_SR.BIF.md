---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 7cd163bbacf4
---
# TIM15_SR.BIF

**Break interrupt flag**

| | |
|---|---|
| Register | [[TIM15_SR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_BIF`, `TIM_SR_BIF_Msk`, `TIM_SR_BIF_Pos` |

## In C
```c
TIM15->SR |= TIM_SR_BIF;    // set
TIM15->SR &= ~TIM_SR_BIF;   // clear
if (TIM15->SR & TIM_SR_BIF) { }  // test
```

## Related
- [[TIM15_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
