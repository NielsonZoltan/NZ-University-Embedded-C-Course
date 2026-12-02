---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: fadf75f9db49
---
# RCC_CFGR

**Clock configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x008` |
| Address | RCC: `0x40021008` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RCC->CFGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [30:28] | [[RCC_CFGR.MCOPRE|MCOPRE]] | read-only | Microcontroller clock output prescaler |
| [26:24] | [[RCC_CFGR.MCOSEL|MCOSEL]] | read-write | Microcontroller clock output |
| [15] | [[RCC_CFGR.STOPWUCK|STOPWUCK]] | read-write | Wakeup from Stop and CSS backup clock selection |
| [13:11] | [[RCC_CFGR.PPRE2|PPRE2]] | read-write | APB high-speed prescaler (APB2) |
| [10:8] | [[RCC_CFGR.PPRE1|PPRE1]] | read-write | PB low-speed prescaler (APB1) |
| [7:4] | [[RCC_CFGR.HPRE|HPRE]] | read-write | AHB prescaler |
| [3:2] | [[RCC_CFGR.SWS|SWS]] | read-only | System clock switch status |
| [1:0] | [[RCC_CFGR.SW|SW]] | read-write | System clock switch |

## Driver functions that use it
[[LL_RCC_ConfigMCO]], [[LL_RCC_GetAHBPrescaler]], [[LL_RCC_GetAPB1Prescaler]], [[LL_RCC_GetAPB2Prescaler]], [[LL_RCC_GetClkAfterWakeFromStop]], [[LL_RCC_GetSysClkSource]], [[LL_RCC_SetAHBPrescaler]], [[LL_RCC_SetAPB1Prescaler]], [[LL_RCC_SetAPB2Prescaler]], [[LL_RCC_SetClkAfterWakeFromStop]], [[LL_RCC_SetSysClkSource]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
