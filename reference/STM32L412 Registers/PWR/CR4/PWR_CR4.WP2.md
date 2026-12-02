---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 7dee1974f6b8
---
# PWR_CR4.WP2

**Wakeup pin WKUP2 polarity**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_WP2`, `PWR_CR4_WP2_Msk`, `PWR_CR4_WP2_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_WP2;    // set
PWR->CR4 &= ~PWR_CR4_WP2;   // clear
if (PWR->CR4 & PWR_CR4_WP2) { }  // test
```

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
