---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: eaaec0ced8f1
---
# PWR_CR2.PVME1

**Peripheral voltage monitoring 1 enable: VDDUSB vs. 1.2V**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_PVME1`, `PWR_CR2_PVME1_Msk`, `PWR_CR2_PVME1_Pos` |

## In C
```c
PWR->CR2 |= PWR_CR2_PVME1;    // set
PWR->CR2 &= ~PWR_CR2_PVME1;   // clear
if (PWR->CR2 & PWR_CR2_PVME1) { }  // test
```

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
