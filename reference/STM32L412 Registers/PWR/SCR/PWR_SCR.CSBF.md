---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: d2ae219581c4
---
# PWR_SCR.CSBF

**Clear standby flag**

| | |
|---|---|
| Register | [[PWR_SCR]] |
| Bits | `[8]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SCR_CSBF`, `PWR_SCR_CSBF_Msk`, `PWR_SCR_CSBF_Pos` |

## In C
```c
PWR->SCR |= PWR_SCR_CSBF;    // set
PWR->SCR &= ~PWR_SCR_CSBF;   // clear
if (PWR->SCR & PWR_SCR_CSBF) { }  // test
```

## Driver functions that use it
[[LL_PWR_ClearFlag_SB]]

## Related
- [[PWR_SCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
