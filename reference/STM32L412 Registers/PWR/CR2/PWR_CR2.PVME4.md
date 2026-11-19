---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: e7cce01331f7
---
# PWR_CR2.PVME4

**Peripheral voltage monitoring 4 enable: VDDA vs. 2.2V**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_PVME4`, `PWR_CR2_PVME4_Msk`, `PWR_CR2_PVME4_Pos` |

## In C
```c
PWR->CR2 |= PWR_CR2_PVME4;    // set
PWR->CR2 &= ~PWR_CR2_PVME4;   // clear
if (PWR->CR2 & PWR_CR2_PVME4) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisablePVM]], [[LL_PWR_EnablePVM]], [[LL_PWR_IsEnabledPVM]]

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
