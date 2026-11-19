---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 6155c2999572
---
# RCC_CFGR.STOPWUCK

**Wakeup from Stop and CSS backup clock selection**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_STOPWUCK`, `RCC_CFGR_STOPWUCK_Msk`, `RCC_CFGR_STOPWUCK_Pos` |

## In C
```c
RCC->CFGR |= RCC_CFGR_STOPWUCK;    // set
RCC->CFGR &= ~RCC_CFGR_STOPWUCK;   // clear
if (RCC->CFGR & RCC_CFGR_STOPWUCK) { }  // test
```

## Driver functions that use it
[[LL_RCC_GetClkAfterWakeFromStop]], [[LL_RCC_SetClkAfterWakeFromStop]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
