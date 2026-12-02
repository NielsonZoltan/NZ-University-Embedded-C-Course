---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 37acfccb084f
---
# PWR_CR1.LPMS

**Low-power mode selection**

| | |
|---|---|
| Register | [[PWR_CR1]] |
| Bits | `[2:0]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR1_LPMS`, `PWR_CR1_LPMS_Msk`, `PWR_CR1_LPMS_Pos` |

## In C
```c
uint32_t v = (PWR->CR1 & PWR_CR1_LPMS_Msk) >> PWR_CR1_LPMS_Pos;  // read
PWR->CR1 = (PWR->CR1 & ~PWR_CR1_LPMS_Msk) | (new_value << PWR_CR1_LPMS_Pos);  // write
```

## Driver functions that use it
[[LL_PWR_GetPowerMode]], [[LL_PWR_SetPowerMode]]

## Related
- [[PWR_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
