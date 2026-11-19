---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: d0458f8330e3
---
# PWR_CR4.WP1

**Wakeup pin WKUP1 polarity**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_WP1`, `PWR_CR4_WP1_Msk`, `PWR_CR4_WP1_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_WP1;    // set
PWR->CR4 &= ~PWR_CR4_WP1;   // clear
if (PWR->CR4 & PWR_CR4_WP1) { }  // test
```

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
