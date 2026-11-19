---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c8abd5b41ced
---
# TIM15_CCER.CC2E

**Capture/Compare 2 output enable**

| | |
|---|---|
| Register | [[TIM15_CCER]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC2E`, `TIM_CCER_CC2E_Msk`, `TIM_CCER_CC2E_Pos` |

## In C
```c
TIM15->CCER |= TIM_CCER_CC2E;    // set
TIM15->CCER &= ~TIM_CCER_CC2E;   // clear
if (TIM15->CCER & TIM_CCER_CC2E) { }  // test
```

## Related
- [[TIM15_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
