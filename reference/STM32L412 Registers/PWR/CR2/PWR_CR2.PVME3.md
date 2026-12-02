---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 6938bceedb90
---
# PWR_CR2.PVME3

**Peripheral voltage monitoring 3 enable: VDDA vs. 1.62V**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_PVME3`, `PWR_CR2_PVME3_Msk`, `PWR_CR2_PVME3_Pos` |

## In C
```c
PWR->CR2 |= PWR_CR2_PVME3;    // set
PWR->CR2 &= ~PWR_CR2_PVME3;   // clear
if (PWR->CR2 & PWR_CR2_PVME3) { }  // test
```

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
