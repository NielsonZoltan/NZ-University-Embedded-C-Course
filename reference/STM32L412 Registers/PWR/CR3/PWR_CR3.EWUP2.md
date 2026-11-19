---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: f10abfab8026
---
# PWR_CR3.EWUP2

**Enable Wakeup pin WKUP2**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR3_EWUP2`, `PWR_CR3_EWUP2_Msk`, `PWR_CR3_EWUP2_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_EWUP2;    // set
PWR->CR3 &= ~PWR_CR3_EWUP2;   // clear
if (PWR->CR3 & PWR_CR3_EWUP2) { }  // test
```

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
