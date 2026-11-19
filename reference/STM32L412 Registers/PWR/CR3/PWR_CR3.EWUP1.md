---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 57fa92415bce
---
# PWR_CR3.EWUP1

**Enable Wakeup pin WKUP1**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR3_EWUP1`, `PWR_CR3_EWUP1_Msk`, `PWR_CR3_EWUP1_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_EWUP1;    // set
PWR->CR3 &= ~PWR_CR3_EWUP1;   // clear
if (PWR->CR3 & PWR_CR3_EWUP1) { }  // test
```

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
