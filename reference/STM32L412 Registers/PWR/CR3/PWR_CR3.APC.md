---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 82891b38b7f9
---
# PWR_CR3.APC

**Apply pull-up and pull-down configuration**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR3_APC`, `PWR_CR3_APC_Msk`, `PWR_CR3_APC_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_APC;    // set
PWR->CR3 &= ~PWR_CR3_APC;   // clear
if (PWR->CR3 & PWR_CR3_APC) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisablePUPDCfg]], [[LL_PWR_EnablePUPDCfg]], [[LL_PWR_IsEnabledPUPDCfg]]

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
