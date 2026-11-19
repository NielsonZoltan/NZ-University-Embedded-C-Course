---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 352dae6a0cb8
---
# TIM2_SR.CC2IF

**Capture/Compare 2 interrupt flag**

| | |
|---|---|
| Register | [[TIM2_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC2IF`, `TIM_SR_CC2IF_Msk`, `TIM_SR_CC2IF_Pos` |

## In C
```c
TIM2->SR |= TIM_SR_CC2IF;    // set
TIM2->SR &= ~TIM_SR_CC2IF;   // clear
if (TIM2->SR & TIM_SR_CC2IF) { }  // test
```

## Related
- [[TIM2_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
