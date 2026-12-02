---
tags: [reference, index, ll, module-exti]
status: stub
gen: 003363fca509
---
# LL EXTI Driver

ST's thin, register-level **LL** (low-layer) driver for EXTI. Source files: `stm32l4xx_ll_exti*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_EXTI_ClearFlag_0_31]] | Clear ExtLine Flags for Lines in range 0 to 31 |
| [[LL_EXTI_ClearFlag_32_63]] | Clear ExtLine Flags for Lines in range 32 to 63 |
| [[LL_EXTI_DeInit]] | De-initialize the EXTI registers to their default reset values. |
| [[LL_EXTI_DisableEvent_0_31]] | Disable ExtiLine Event request for Lines in range 0 to 31 |
| [[LL_EXTI_DisableEvent_32_63]] | Disable ExtiLine Event request for Lines in range 32 to 63 |
| [[LL_EXTI_DisableFallingTrig_0_31]] | Disable ExtiLine Falling Edge Trigger for Lines in range 0 to 31 |
| [[LL_EXTI_DisableFallingTrig_32_63]] | Disable ExtiLine Falling Edge Trigger for Lines in range 32 to 63 |
| [[LL_EXTI_DisableIT_0_31]] | Disable ExtiLine Interrupt request for Lines in range 0 to 31 |
| [[LL_EXTI_DisableIT_32_63]] | Disable ExtiLine Interrupt request for Lines in range 32 to 63 |
| [[LL_EXTI_DisableRisingTrig_0_31]] | Disable ExtiLine Rising Edge Trigger for Lines in range 0 to 31 |
| [[LL_EXTI_DisableRisingTrig_32_63]] | Disable ExtiLine Rising Edge Trigger for Lines in range 32 to 63 |
| [[LL_EXTI_EnableEvent_0_31]] | Enable ExtiLine Event request for Lines in range 0 to 31 |
| [[LL_EXTI_EnableEvent_32_63]] | Enable ExtiLine Event request for Lines in range 32 to 63 |
| [[LL_EXTI_EnableFallingTrig_0_31]] | Enable ExtiLine Falling Edge Trigger for Lines in range 0 to 31 |
| [[LL_EXTI_EnableFallingTrig_32_63]] | Enable ExtiLine Falling Edge Trigger for Lines in range 32 to 63 |
| [[LL_EXTI_EnableIT_0_31]] | Enable ExtiLine Interrupt request for Lines in range 0 to 31 |
| [[LL_EXTI_EnableIT_32_63]] | Enable ExtiLine Interrupt request for Lines in range 32 to 63 |
| [[LL_EXTI_EnableRisingTrig_0_31]] | Enable ExtiLine Rising Edge Trigger for Lines in range 0 to 31 |
| [[LL_EXTI_EnableRisingTrig_32_63]] | Enable ExtiLine Rising Edge Trigger for Lines in range 32 to 63 |
| [[LL_EXTI_GenerateSWI_0_31]] | Generate a software Interrupt Event for Lines in range 0 to 31 |
| [[LL_EXTI_GenerateSWI_32_63]] | Generate a software Interrupt Event for Lines in range 32 to 63 |
| [[LL_EXTI_Init]] | Initialize the EXTI registers according to the specified parameters in EXTI_InitStruct. |
| [[LL_EXTI_IsActiveFlag_0_31]] | Check if the ExtLine Flag is set or not for Lines in range 0 to 31 |
| [[LL_EXTI_IsActiveFlag_32_63]] | Check if the ExtLine Flag is set or not for Lines in range 32 to 63 |
| [[LL_EXTI_IsEnabledEvent_0_31]] | Indicate if ExtiLine Event request is enabled for Lines in range 0 to 31 |
| [[LL_EXTI_IsEnabledEvent_32_63]] | Indicate if ExtiLine Event request is enabled for Lines in range 32 to 63 |
| [[LL_EXTI_IsEnabledFallingTrig_0_31]] | Check if falling edge trigger is enabled for Lines in range 0 to 31 |
| [[LL_EXTI_IsEnabledFallingTrig_32_63]] | Check if falling edge trigger is enabled for Lines in range 32 to 63 |
| [[LL_EXTI_IsEnabledIT_0_31]] | Indicate if ExtiLine Interrupt request is enabled for Lines in range 0 to 31 |
| [[LL_EXTI_IsEnabledIT_32_63]] | Indicate if ExtiLine Interrupt request is enabled for Lines in range 32 to 63 |
| [[LL_EXTI_IsEnabledRisingTrig_0_31]] | Check if rising edge trigger is enabled for Lines in range 0 to 31 |
| [[LL_EXTI_IsEnabledRisingTrig_32_63]] | Check if rising edge trigger is enabled for Lines in range 32 to 63 |
| [[LL_EXTI_ReadFlag_0_31]] | Read ExtLine Combination Flag for Lines in range 0 to 31 |
| [[LL_EXTI_ReadFlag_32_63]] | Read ExtLine Combination Flag for Lines in range 32 to 63 |
| [[LL_EXTI_StructInit]] | Set each @ref LL_EXTI_InitTypeDef field to default value. |

## Related
- [[EXTI]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
