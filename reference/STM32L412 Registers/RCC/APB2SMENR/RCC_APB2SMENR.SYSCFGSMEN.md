---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 655f3286ae11
---
# RCC_APB2SMENR.SYSCFGSMEN

**SYSCFG clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB2SMENR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB2SMENR_SYSCFGSMEN`, `RCC_APB2SMENR_SYSCFGSMEN_Msk`, `RCC_APB2SMENR_SYSCFGSMEN_Pos` |

## In C
```c
RCC->APB2SMENR |= RCC_APB2SMENR_SYSCFGSMEN;    // set
RCC->APB2SMENR &= ~RCC_APB2SMENR_SYSCFGSMEN;   // clear
if (RCC->APB2SMENR & RCC_APB2SMENR_SYSCFGSMEN) { }  // test
```

## Related
- [[RCC_APB2SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
