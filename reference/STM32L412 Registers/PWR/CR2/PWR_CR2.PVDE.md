---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 125c90e68dc1
---
# PWR_CR2.PVDE

**Power voltage detector enable**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_PVDE`, `PWR_CR2_PVDE_Msk`, `PWR_CR2_PVDE_Pos` |

## In C
```c
PWR->CR2 |= PWR_CR2_PVDE;    // set
PWR->CR2 &= ~PWR_CR2_PVDE;   // clear
if (PWR->CR2 & PWR_CR2_PVDE) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisablePVD]], [[LL_PWR_EnablePVD]], [[LL_PWR_IsEnabledPVD]]

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
