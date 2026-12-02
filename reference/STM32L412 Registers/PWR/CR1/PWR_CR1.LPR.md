---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 8b52b8de3a3b
---
# PWR_CR1.LPR

**Low-power run**

| | |
|---|---|
| Register | [[PWR_CR1]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR1_LPR`, `PWR_CR1_LPR_Msk`, `PWR_CR1_LPR_Pos` |

## In C
```c
PWR->CR1 |= PWR_CR1_LPR;    // set
PWR->CR1 &= ~PWR_CR1_LPR;   // clear
if (PWR->CR1 & PWR_CR1_LPR) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableLowPowerRunMode]], [[LL_PWR_EnableLowPowerRunMode]], [[LL_PWR_EnterLowPowerRunMode]], [[LL_PWR_ExitLowPowerRunMode]], [[LL_PWR_IsEnabledLowPowerRunMode]]

## Related
- [[PWR_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
