---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: bd0e99f4b69b
---
# PWR_CR3.EIWUL

**Enable internal wakeup line**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `PWR_CR3_EIWUL`, `PWR_CR3_EIWUL_Msk`, `PWR_CR3_EIWUL_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_EIWUL;    // set
PWR->CR3 &= ~PWR_CR3_EIWUL;   // clear
if (PWR->CR3 & PWR_CR3_EIWUL) { }  // test
```

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
