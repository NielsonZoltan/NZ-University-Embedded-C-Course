---
tags: [reference, index, ll, module-dma]
status: stub
gen: b5802a744427
---
# LL DMA Driver

ST's thin, register-level **LL** (low-layer) driver for DMA. Source files: `stm32l4xx_ll_dma*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_DMA_ClearFlag_GI1]] | Clear Channel 1 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI2]] | Clear Channel 2 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI3]] | Clear Channel 3 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI4]] | Clear Channel 4 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI5]] | Clear Channel 5 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI6]] | Clear Channel 6 global interrupt flag. |
| [[LL_DMA_ClearFlag_GI7]] | Clear Channel 7 global interrupt flag. |
| [[LL_DMA_ClearFlag_HT1]] | Clear Channel 1 half transfer flag. |
| [[LL_DMA_ClearFlag_HT2]] | Clear Channel 2 half transfer flag. |
| [[LL_DMA_ClearFlag_HT3]] | Clear Channel 3 half transfer flag. |
| [[LL_DMA_ClearFlag_HT4]] | Clear Channel 4 half transfer flag. |
| [[LL_DMA_ClearFlag_HT5]] | Clear Channel 5 half transfer flag. |
| [[LL_DMA_ClearFlag_HT6]] | Clear Channel 6 half transfer flag. |
| [[LL_DMA_ClearFlag_HT7]] | Clear Channel 7 half transfer flag. |
| [[LL_DMA_ClearFlag_TC1]] | Clear Channel 1 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC2]] | Clear Channel 2 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC3]] | Clear Channel 3 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC4]] | Clear Channel 4 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC5]] | Clear Channel 5 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC6]] | Clear Channel 6 transfer complete flag. |
| [[LL_DMA_ClearFlag_TC7]] | Clear Channel 7 transfer complete flag. |
| [[LL_DMA_ClearFlag_TE1]] | Clear Channel 1 transfer error flag. |
| [[LL_DMA_ClearFlag_TE2]] | Clear Channel 2 transfer error flag. |
| [[LL_DMA_ClearFlag_TE3]] | Clear Channel 3 transfer error flag. |
| [[LL_DMA_ClearFlag_TE4]] | Clear Channel 4 transfer error flag. |
| [[LL_DMA_ClearFlag_TE5]] | Clear Channel 5 transfer error flag. |
| [[LL_DMA_ClearFlag_TE6]] | Clear Channel 6 transfer error flag. |
| [[LL_DMA_ClearFlag_TE7]] | Clear Channel 7 transfer error flag. |
| [[LL_DMA_ConfigAddresses]] | Configure the Source and Destination addresses. |
| [[LL_DMA_ConfigTransfer]] | Configure all parameters link to DMA transfer. |
| [[LL_DMA_DeInit]] | De-initialize the DMA registers to their default reset values. |
| [[LL_DMA_DisableChannel]] | Disable DMA channel. |
| [[LL_DMA_DisableIT_HT]] | Disable Half transfer interrupt. |
| [[LL_DMA_DisableIT_TC]] | Disable Transfer complete interrupt. |
| [[LL_DMA_DisableIT_TE]] | Disable Transfer error interrupt. |
| [[LL_DMA_EnableChannel]] | Enable DMA channel. |
| [[LL_DMA_EnableIT_HT]] | Enable Half transfer interrupt. |
| [[LL_DMA_EnableIT_TC]] | Enable Transfer complete interrupt. |
| [[LL_DMA_EnableIT_TE]] | Enable Transfer error interrupt. |
| [[LL_DMA_GetChannelPriorityLevel]] | Get Channel priority level. |
| [[LL_DMA_GetDataLength]] | Get Number of data to transfer. |
| [[LL_DMA_GetDataTransferDirection]] | Get Data transfer direction (read from peripheral or from memory). |
| [[LL_DMA_GetM2MDstAddress]] | Get the Memory to Memory Destination address. |
| [[LL_DMA_GetM2MSrcAddress]] | Get the Memory to Memory Source address. |
| [[LL_DMA_GetMemoryAddress]] | Get Memory address. |
| [[LL_DMA_GetMemoryIncMode]] | Get Memory increment mode. |
| [[LL_DMA_GetMemorySize]] | Get Memory size. |
| [[LL_DMA_GetMode]] | Get DMA mode circular or normal. |
| [[LL_DMA_GetPeriphAddress]] | Get Peripheral address. |
| [[LL_DMA_GetPeriphIncMode]] | Get Peripheral increment mode. |
| [[LL_DMA_GetPeriphRequest]] | Get DMA request for DMA Channels on DMAMUX Channel x. |
| [[LL_DMA_GetPeriphSize]] | Get Peripheral size. |
| [[LL_DMA_Init]] | Initialize the DMA registers according to the specified parameters in DMA_InitStruct. |
| [[LL_DMA_IsActiveFlag_GI1]] | Get Channel 1 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI2]] | Get Channel 2 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI3]] | Get Channel 3 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI4]] | Get Channel 4 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI5]] | Get Channel 5 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI6]] | Get Channel 6 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_GI7]] | Get Channel 7 global interrupt flag. |
| [[LL_DMA_IsActiveFlag_HT1]] | Get Channel 1 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT2]] | Get Channel 2 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT3]] | Get Channel 3 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT4]] | Get Channel 4 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT5]] | Get Channel 5 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT6]] | Get Channel 6 half transfer flag. |
| [[LL_DMA_IsActiveFlag_HT7]] | Get Channel 7 half transfer flag. |
| [[LL_DMA_IsActiveFlag_TC1]] | Get Channel 1 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC2]] | Get Channel 2 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC3]] | Get Channel 3 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC4]] | Get Channel 4 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC5]] | Get Channel 5 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC6]] | Get Channel 6 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TC7]] | Get Channel 7 transfer complete flag. |
| [[LL_DMA_IsActiveFlag_TE1]] | Get Channel 1 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE2]] | Get Channel 2 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE3]] | Get Channel 3 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE4]] | Get Channel 4 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE5]] | Get Channel 5 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE6]] | Get Channel 6 transfer error flag. |
| [[LL_DMA_IsActiveFlag_TE7]] | Get Channel 7 transfer error flag. |
| [[LL_DMA_IsEnabledChannel]] | Check if DMA channel is enabled or disabled. |
| [[LL_DMA_IsEnabledIT_HT]] | Check if Half transfer Interrupt is enabled. |
| [[LL_DMA_IsEnabledIT_TC]] | Check if Transfer complete Interrupt is enabled. |
| [[LL_DMA_IsEnabledIT_TE]] | Check if Transfer error Interrupt is enabled. |
| [[LL_DMA_SetChannelPriorityLevel]] | Set Channel priority level. |
| [[LL_DMA_SetDataLength]] | Set Number of data to transfer. |
| [[LL_DMA_SetDataTransferDirection]] | Set Data transfer direction (read from peripheral or from memory). |
| [[LL_DMA_SetM2MDstAddress]] | Set the Memory to Memory Destination address. |
| [[LL_DMA_SetM2MSrcAddress]] | Set the Memory to Memory Source address. |
| [[LL_DMA_SetMemoryAddress]] | Set the Memory address. |
| [[LL_DMA_SetMemoryIncMode]] | Set Memory increment mode. |
| [[LL_DMA_SetMemorySize]] | Set Memory size. |
| [[LL_DMA_SetMode]] | Set DMA mode circular or normal. |
| [[LL_DMA_SetPeriphAddress]] | Set the Peripheral address. |
| [[LL_DMA_SetPeriphIncMode]] | Set Peripheral increment mode. |
| [[LL_DMA_SetPeriphRequest]] | Set DMA request for DMA Channels on DMAMUX Channel x. |
| [[LL_DMA_SetPeriphSize]] | Set Peripheral size. |
| [[LL_DMA_StructInit]] | Set each @ref LL_DMA_InitTypeDef field to default value. |

## Related
- [[DMA]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
