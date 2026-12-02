---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: fde552404a91
---
# PWR_CR2.USV

**VDDUSB USB supply valid**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_USV`, `PWR_CR2_USV_Msk`, `PWR_CR2_USV_Pos` |

## In C
```c
PWR->CR2 |= PWR_CR2_USV;    // set
PWR->CR2 &= ~PWR_CR2_USV;   // clear
if (PWR->CR2 & PWR_CR2_USV) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableVddUSB]], [[LL_PWR_EnableVddUSB]], [[LL_PWR_IsEnabledVddUSB]]

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
