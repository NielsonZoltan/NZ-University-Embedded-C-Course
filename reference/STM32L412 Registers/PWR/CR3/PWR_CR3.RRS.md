---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 9f710918d156
---
# PWR_CR3.RRS

**SRAM2 retention in Standby mode**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR3_RRS`, `PWR_CR3_RRS_Msk`, `PWR_CR3_RRS_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_RRS;    // set
PWR->CR3 &= ~PWR_CR3_RRS;   // clear
if (PWR->CR3 & PWR_CR3_RRS) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableSRAM2Retention]], [[LL_PWR_EnableSRAM2Retention]], [[LL_PWR_GetSRAM2ContentRetention]], [[LL_PWR_IsEnabledSRAM2Retention]], [[LL_PWR_SetSRAM2ContentRetention]]

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
