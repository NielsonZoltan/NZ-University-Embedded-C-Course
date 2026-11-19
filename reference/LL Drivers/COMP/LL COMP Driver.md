---
tags: [reference, index, ll, module-comp]
status: stub
gen: 5b8afc51a070
---
# LL COMP Driver

ST's thin, register-level **LL** (low-layer) driver for COMP. Source files: `stm32l4xx_ll_comp*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_COMP_ConfigInputs]] | Set comparator inputs minus (inverting) and plus (non-inverting). |
| [[LL_COMP_DeInit]] | De-initialize registers of the selected COMP instance to their default reset values. |
| [[LL_COMP_Disable]] | Disable comparator instance. |
| [[LL_COMP_Enable]] | Enable comparator instance. |
| [[LL_COMP_GetCommonWindowMode]] | Get window mode of a pair of comparators instances (2 consecutive COMP instances COMP<x> and COMP<x+1>). |
| [[LL_COMP_GetInputHysteresis]] | Get comparator instance hysteresis mode of the minus (inverting) input. |
| [[LL_COMP_GetInputMinus]] | Get comparator input minus (inverting). |
| [[LL_COMP_GetInputPlus]] | Get comparator input plus (non-inverting). |
| [[LL_COMP_GetOutputBlankingSource]] | Get comparator instance blanking source. |
| [[LL_COMP_GetOutputPolarity]] | Get comparator instance output polarity. |
| [[LL_COMP_GetPowerMode]] | Get comparator instance operating mode to adjust power and speed. |
| [[LL_COMP_Init]] | Initialize some features of COMP instance. |
| [[LL_COMP_IsEnabled]] | Get comparator enable state (0: COMP is disabled, 1: COMP is enabled) |
| [[LL_COMP_IsLocked]] | Get comparator lock state (0: COMP is unlocked, 1: COMP is locked). |
| [[LL_COMP_Lock]] | Lock comparator instance. |
| [[LL_COMP_ReadOutputLevel]] | Read comparator instance output level. |
| [[LL_COMP_SetCommonWindowMode]] | Set window mode of a pair of comparators instances (2 consecutive COMP instances COMP<x> and COMP<x+1>). |
| [[LL_COMP_SetInputHysteresis]] | Set comparator instance hysteresis mode of the input minus (inverting input). |
| [[LL_COMP_SetInputMinus]] | Set comparator input minus (inverting). |
| [[LL_COMP_SetInputPlus]] | Set comparator input plus (non-inverting). |
| [[LL_COMP_SetOutputBlankingSource]] | Set comparator instance blanking source. |
| [[LL_COMP_SetOutputPolarity]] | Set comparator instance output polarity. |
| [[LL_COMP_SetPowerMode]] | Set comparator instance operating mode to adjust power and speed. |
| [[LL_COMP_StructInit]] | Set each @ref LL_COMP_InitTypeDef field to default value. |

## Related
- [[Analog Comparator]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
