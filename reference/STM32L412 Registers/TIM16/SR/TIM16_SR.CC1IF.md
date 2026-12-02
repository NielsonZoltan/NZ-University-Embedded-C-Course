---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d0edd61d355a
---
# TIM16_SR.CC1IF

**Capture/compare 1 interrupt flag**

| | |
|---|---|
| Register | [[TIM16_SR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC1IF`, `TIM_SR_CC1IF_Msk`, `TIM_SR_CC1IF_Pos` |

## In C
```c
TIM16->SR |= TIM_SR_CC1IF;    // set
TIM16->SR &= ~TIM_SR_CC1IF;   // clear
if (TIM16->SR & TIM_SR_CC1IF) { }  // test
```

## Related
- [[TIM16_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
