---
tags: [reference, index, ll, module-tim]
status: stub
gen: c8790f8c495a
---
# LL TIM Driver

ST's thin, register-level **LL** (low-layer) driver for TIM. Source files: `stm32l4xx_ll_tim*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_TIM_BDTR_Init]] | Configure the Break and Dead Time feature of the timer instance. |
| [[LL_TIM_BDTR_StructInit]] | Set the fields of the Break and Dead Time configuration data structure to their default values. |
| [[LL_TIM_CC_DisableChannel]] | Disable capture/compare channels. |
| [[LL_TIM_CC_DisablePreload]] | Disable the capture/compare control bits (CCxE, CCxNE and OCxM) preload. |
| [[LL_TIM_CC_EnableChannel]] | Enable capture/compare channels. |
| [[LL_TIM_CC_EnablePreload]] | Enable the capture/compare control bits (CCxE, CCxNE and OCxM) preload. |
| [[LL_TIM_CC_GetDMAReqTrigger]] | Get actual trigger of the capture/compare DMA request. |
| [[LL_TIM_CC_IsEnabledChannel]] | Indicate whether channel(s) is(are) enabled. |
| [[LL_TIM_CC_IsEnabledPreload]] | Indicates whether the capture/compare control bits (CCxE, CCxNE and OCxM) preload is enabled. |
| [[LL_TIM_CC_SetDMAReqTrigger]] | Set the trigger of the capture/compare DMA request. |
| [[LL_TIM_CC_SetLockLevel]] | Set the lock level to freeze the configuration of several capture/compare parameters. |
| [[LL_TIM_CC_SetUpdate]] | Set the updated source of the capture/compare control bits (CCxE, CCxNE and OCxM). |
| [[LL_TIM_ClearFlag_BRK]] | Clear the break interrupt flag (BIF). |
| [[LL_TIM_ClearFlag_BRK2]] | Clear the break 2 interrupt flag (B2IF). |
| [[LL_TIM_ClearFlag_CC1]] | Clear the Capture/Compare 1 interrupt flag (CC1F). |
| [[LL_TIM_ClearFlag_CC1OVR]] | Clear the Capture/Compare 1 over-capture interrupt flag (CC1OF). |
| [[LL_TIM_ClearFlag_CC2]] | Clear the Capture/Compare 2 interrupt flag (CC2F). |
| [[LL_TIM_ClearFlag_CC2OVR]] | Clear the Capture/Compare 2 over-capture interrupt flag (CC2OF). |
| [[LL_TIM_ClearFlag_CC3]] | Clear the Capture/Compare 3 interrupt flag (CC3F). |
| [[LL_TIM_ClearFlag_CC3OVR]] | Clear the Capture/Compare 3 over-capture interrupt flag (CC3OF). |
| [[LL_TIM_ClearFlag_CC4]] | Clear the Capture/Compare 4 interrupt flag (CC4F). |
| [[LL_TIM_ClearFlag_CC4OVR]] | Clear the Capture/Compare 4 over-capture interrupt flag (CC4OF). |
| [[LL_TIM_ClearFlag_CC5]] | Clear the Capture/Compare 5 interrupt flag (CC5F). |
| [[LL_TIM_ClearFlag_CC6]] | Clear the Capture/Compare 6 interrupt flag (CC6F). |
| [[LL_TIM_ClearFlag_COM]] | Clear the commutation interrupt flag (COMIF). |
| [[LL_TIM_ClearFlag_SYSBRK]] | Clear the system break interrupt flag (SBIF). |
| [[LL_TIM_ClearFlag_TRIG]] | Clear the trigger interrupt flag (TIF). |
| [[LL_TIM_ClearFlag_UPDATE]] | Clear the update interrupt flag (UIF). |
| [[LL_TIM_ConfigBRK]] | Configure the break input. |
| [[LL_TIM_ConfigBRK2]] | Configure the break 2 input. |
| [[LL_TIM_ConfigDMABurst]] | Configures the timer DMA burst feature. |
| [[LL_TIM_ConfigETR]] | Configure the external trigger (ETR) input. |
| [[LL_TIM_DeInit]] | Set TIMx registers to their reset values. |
| [[LL_TIM_DisableARRPreload]] | Disable auto-reload (ARR) preload. |
| [[LL_TIM_DisableAllOutputs]] | Disable the outputs (reset the MOE bit in TIMx_BDTR register). |
| [[LL_TIM_DisableAutomaticOutput]] | Disable automatic output (MOE can be set only by software). |
| [[LL_TIM_DisableBRK]] | Disable the break function. |
| [[LL_TIM_DisableBRK2]] | Disable the break 2 function. |
| [[LL_TIM_DisableBreakInputSource]] | Disable the signals connected to the designated timer break input. |
| [[LL_TIM_DisableCounter]] | Disable timer counter. |
| [[LL_TIM_DisableDMAReq_CC1]] | Disable capture/compare 1 DMA request (CC1DE). |
| [[LL_TIM_DisableDMAReq_CC2]] | Disable capture/compare 2 DMA request (CC2DE). |
| [[LL_TIM_DisableDMAReq_CC3]] | Disable capture/compare 3 DMA request (CC3DE). |
| [[LL_TIM_DisableDMAReq_CC4]] | Disable capture/compare 4 DMA request (CC4DE). |
| [[LL_TIM_DisableDMAReq_COM]] | Disable commutation DMA request (COMDE). |
| [[LL_TIM_DisableDMAReq_TRIG]] | Disable trigger interrupt (TDE). |
| [[LL_TIM_DisableDMAReq_UPDATE]] | Disable update DMA request (UDE). |
| [[LL_TIM_DisableExternalClock]] | Disable external clock mode 2. |
| [[LL_TIM_DisableIT_BRK]] | Disable break interrupt (BIE). |
| [[LL_TIM_DisableIT_CC1]] | Disable capture/compare 1 interrupt (CC1IE). |
| [[LL_TIM_DisableIT_CC2]] | Disable capture/compare 2 interrupt (CC2IE). |
| [[LL_TIM_DisableIT_CC3]] | Disable capture/compare 3 interrupt (CC3IE). |
| [[LL_TIM_DisableIT_CC4]] | Disable capture/compare 4 interrupt (CC4IE). |
| [[LL_TIM_DisableIT_COM]] | Disable commutation interrupt (COMIE). |
| [[LL_TIM_DisableIT_TRIG]] | Disable trigger interrupt (TIE). |
| [[LL_TIM_DisableIT_UPDATE]] | Disable update interrupt (UIE). |
| [[LL_TIM_DisableMasterSlaveMode]] | Disable the Master/Slave mode. |
| [[LL_TIM_DisableUIFRemap]] | Disable update interrupt flag (UIF) remapping. |
| [[LL_TIM_DisableUpdateEvent]] | Disable update event generation. |
| [[LL_TIM_ENCODER_Init]] | Configure the encoder interface of the timer instance. |
| [[LL_TIM_ENCODER_StructInit]] | Fills each TIM_EncoderInitStruct field with its default value |
| [[LL_TIM_EnableARRPreload]] | Enable auto-reload (ARR) preload. |
| [[LL_TIM_EnableAllOutputs]] | Enable the outputs (set the MOE bit in TIMx_BDTR register). |
| [[LL_TIM_EnableAutomaticOutput]] | Enable automatic output (MOE can be set by software or automatically when a break input is active). |
| [[LL_TIM_EnableBRK]] | Enable the break function. |
| [[LL_TIM_EnableBRK2]] | Enable the break 2 function. |
| [[LL_TIM_EnableBreakInputSource]] | Enable the signals connected to the designated timer break input. |
| [[LL_TIM_EnableCounter]] | Enable timer counter. |
| [[LL_TIM_EnableDMAReq_CC1]] | Enable capture/compare 1 DMA request (CC1DE). |
| [[LL_TIM_EnableDMAReq_CC2]] | Enable capture/compare 2 DMA request (CC2DE). |
| [[LL_TIM_EnableDMAReq_CC3]] | Enable capture/compare 3 DMA request (CC3DE). |
| [[LL_TIM_EnableDMAReq_CC4]] | Enable capture/compare 4 DMA request (CC4DE). |
| [[LL_TIM_EnableDMAReq_COM]] | Enable commutation DMA request (COMDE). |
| [[LL_TIM_EnableDMAReq_TRIG]] | Enable trigger interrupt (TDE). |
| [[LL_TIM_EnableDMAReq_UPDATE]] | Enable update DMA request (UDE). |
| [[LL_TIM_EnableExternalClock]] | Enable external clock mode 2. |
| [[LL_TIM_EnableIT_BRK]] | Enable break interrupt (BIE). |
| [[LL_TIM_EnableIT_CC1]] | Enable capture/compare 1 interrupt (CC1IE). |
| [[LL_TIM_EnableIT_CC2]] | Enable capture/compare 2 interrupt (CC2IE). |
| [[LL_TIM_EnableIT_CC3]] | Enable capture/compare 3 interrupt (CC3IE). |
| [[LL_TIM_EnableIT_CC4]] | Enable capture/compare 4 interrupt (CC4IE). |
| [[LL_TIM_EnableIT_COM]] | Enable commutation interrupt (COMIE). |
| [[LL_TIM_EnableIT_TRIG]] | Enable trigger interrupt (TIE). |
| [[LL_TIM_EnableIT_UPDATE]] | Enable update interrupt (UIE). |
| [[LL_TIM_EnableMasterSlaveMode]] | Enable the Master/Slave mode. |
| [[LL_TIM_EnableUIFRemap]] | Force a continuous copy of the update interrupt flag (UIF) into the timer counter register (bit 31). |
| [[LL_TIM_EnableUpdateEvent]] | Enable update event generation. |
| [[LL_TIM_GenerateEvent_BRK]] | Generate break event. |
| [[LL_TIM_GenerateEvent_BRK2]] | Generate break 2 event. |
| [[LL_TIM_GenerateEvent_CC1]] | Generate Capture/Compare 1 event. |
| [[LL_TIM_GenerateEvent_CC2]] | Generate Capture/Compare 2 event. |
| [[LL_TIM_GenerateEvent_CC3]] | Generate Capture/Compare 3 event. |
| [[LL_TIM_GenerateEvent_CC4]] | Generate Capture/Compare 4 event. |
| [[LL_TIM_GenerateEvent_COM]] | Generate commutation event. |
| [[LL_TIM_GenerateEvent_TRIG]] | Generate trigger event. |
| [[LL_TIM_GenerateEvent_UPDATE]] | Generate an update event. |
| [[LL_TIM_GetAutoReload]] | Get the auto-reload value. |
| [[LL_TIM_GetClockDivision]] | Get the actual division ratio between the timer clock and the sampling clock used by the dead-time generators (when supported) and the digital filters. |
| [[LL_TIM_GetCounter]] | Get the counter value. |
| [[LL_TIM_GetCounterMode]] | Get actual counter mode. |
| [[LL_TIM_GetDirection]] | Get the current direction of the counter |
| [[LL_TIM_GetOnePulseMode]] | Get actual one pulse mode. |
| [[LL_TIM_GetPrescaler]] | Get the prescaler value. |
| [[LL_TIM_GetRepetitionCounter]] | Get the repetition counter value. |
| [[LL_TIM_GetUpdateSource]] | Get actual event update source |
| [[LL_TIM_HALLSENSOR_Init]] | Configure the Hall sensor interface of the timer instance. |
| [[LL_TIM_HALLSENSOR_StructInit]] | Set the fields of the TIMx Hall sensor interface configuration data structure to their default values. |
| [[LL_TIM_IC_Config]] | Configure input channel. |
| [[LL_TIM_IC_DisableXORCombination]] | Disconnect the TIMx_CH1, CH2 and CH3 pins from the TI1 input. |
| [[LL_TIM_IC_EnableXORCombination]] | Connect the TIMx_CH1, CH2 and CH3 pins to the TI1 input (XOR combination). |
| [[LL_TIM_IC_GetActiveInput]] | Get the current active input. |
| [[LL_TIM_IC_GetCaptureCH1]] | Get captured value for input channel 1. |
| [[LL_TIM_IC_GetCaptureCH2]] | Get captured value for input channel 2. |
| [[LL_TIM_IC_GetCaptureCH3]] | Get captured value for input channel 3. |
| [[LL_TIM_IC_GetCaptureCH4]] | Get captured value for input channel 4. |
| [[LL_TIM_IC_GetFilter]] | Get the input filter duration. |
| [[LL_TIM_IC_GetPolarity]] | Get the current input channel polarity. |
| [[LL_TIM_IC_GetPrescaler]] | Get the current prescaler value acting on an input channel. |
| [[LL_TIM_IC_Init]] | Configure the TIMx input channel. |
| [[LL_TIM_IC_IsEnabledXORCombination]] | Indicates whether the TIMx_CH1, CH2 and CH3 pins are connectected to the TI1 input. |
| [[LL_TIM_IC_SetActiveInput]] | Set the active input. |
| [[LL_TIM_IC_SetFilter]] | Set the input filter duration. |
| [[LL_TIM_IC_SetPolarity]] | Set the input channel polarity. |
| [[LL_TIM_IC_SetPrescaler]] | Set the prescaler of input channel. |
| [[LL_TIM_IC_StructInit]] | Set the fields of the TIMx input channel configuration data structure to their default values. |
| [[LL_TIM_Init]] | Configure the TIMx time base unit. |
| [[LL_TIM_IsActiveFlag_BRK]] | Indicate whether break interrupt flag (BIF) is set (break interrupt is pending). |
| [[LL_TIM_IsActiveFlag_BRK2]] | Indicate whether break 2 interrupt flag (B2IF) is set (break 2 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC1]] | Indicate whether Capture/Compare 1 interrupt flag (CC1F) is set (Capture/Compare 1 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC1OVR]] | Indicate whether Capture/Compare 1 over-capture interrupt flag (CC1OF) is set (Capture/Compare 1 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC2]] | Indicate whether Capture/Compare 2 interrupt flag (CC2F) is set (Capture/Compare 2 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC2OVR]] | Indicate whether Capture/Compare 2 over-capture interrupt flag (CC2OF) is set (Capture/Compare 2 over-capture interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC3]] | Indicate whether Capture/Compare 3 interrupt flag (CC3F) is set (Capture/Compare 3 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC3OVR]] | Indicate whether Capture/Compare 3 over-capture interrupt flag (CC3OF) is set (Capture/Compare 3 over-capture interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC4]] | Indicate whether Capture/Compare 4 interrupt flag (CC4F) is set (Capture/Compare 4 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC4OVR]] | Indicate whether Capture/Compare 4 over-capture interrupt flag (CC4OF) is set (Capture/Compare 4 over-capture interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC5]] | Indicate whether Capture/Compare 5 interrupt flag (CC5F) is set (Capture/Compare 5 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_CC6]] | Indicate whether Capture/Compare 6 interrupt flag (CC6F) is set (Capture/Compare 6 interrupt is pending). |
| [[LL_TIM_IsActiveFlag_COM]] | Indicate whether commutation interrupt flag (COMIF) is set (commutation interrupt is pending). |
| [[LL_TIM_IsActiveFlag_SYSBRK]] | Indicate whether system break interrupt flag (SBIF) is set (system break interrupt is pending). |
| [[LL_TIM_IsActiveFlag_TRIG]] | Indicate whether trigger interrupt flag (TIF) is set (trigger interrupt is pending). |
| [[LL_TIM_IsActiveFlag_UPDATE]] | Indicate whether update interrupt flag (UIF) is set (update interrupt is pending). |
| [[LL_TIM_IsActiveUIFCPY]] | Indicate whether update interrupt flag (UIF) copy is set. |
| [[LL_TIM_IsEnabledARRPreload]] | Indicates whether auto-reload (ARR) preload is enabled. |
| [[LL_TIM_IsEnabledAllOutputs]] | Indicates whether outputs are enabled. |
| [[LL_TIM_IsEnabledAutomaticOutput]] | Indicate whether automatic output is enabled. |
| [[LL_TIM_IsEnabledCounter]] | Indicates whether the timer counter is enabled. |
| [[LL_TIM_IsEnabledDMAReq_CC1]] | Indicates whether the capture/compare 1 DMA request (CC1DE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_CC2]] | Indicates whether the capture/compare 2 DMA request (CC2DE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_CC3]] | Indicates whether the capture/compare 3 DMA request (CC3DE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_CC4]] | Indicates whether the capture/compare 4 DMA request (CC4DE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_COM]] | Indicates whether the commutation DMA request (COMDE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_TRIG]] | Indicates whether the trigger interrupt (TDE) is enabled. |
| [[LL_TIM_IsEnabledDMAReq_UPDATE]] | Indicates whether the update DMA request (UDE) is enabled. |
| [[LL_TIM_IsEnabledExternalClock]] | Indicate whether external clock mode 2 is enabled. |
| [[LL_TIM_IsEnabledIT_BRK]] | Indicates whether the break interrupt (BIE) is enabled. |
| [[LL_TIM_IsEnabledIT_CC1]] | Indicates whether the capture/compare 1 interrupt (CC1IE) is enabled. |
| [[LL_TIM_IsEnabledIT_CC2]] | Indicates whether the capture/compare 2 interrupt (CC2IE) is enabled. |
| [[LL_TIM_IsEnabledIT_CC3]] | Indicates whether the capture/compare 3 interrupt (CC3IE) is enabled. |
| [[LL_TIM_IsEnabledIT_CC4]] | Indicates whether the capture/compare 4 interrupt (CC4IE) is enabled. |
| [[LL_TIM_IsEnabledIT_COM]] | Indicates whether the commutation interrupt (COMIE) is enabled. |
| [[LL_TIM_IsEnabledIT_TRIG]] | Indicates whether the trigger interrupt (TIE) is enabled. |
| [[LL_TIM_IsEnabledIT_UPDATE]] | Indicates whether the update interrupt (UIE) is enabled. |
| [[LL_TIM_IsEnabledMasterSlaveMode]] | Indicates whether the Master/Slave mode is enabled. |
| [[LL_TIM_IsEnabledUpdateEvent]] | Indicates whether update event generation is enabled. |
| [[LL_TIM_OC_ConfigOutput]] | Configure an output channel. |
| [[LL_TIM_OC_DisableClear]] | Disable clearing the output channel on an external event. |
| [[LL_TIM_OC_DisableFast]] | Disable fast mode for the output channel. |
| [[LL_TIM_OC_DisablePreload]] | Disable compare register (TIMx_CCRx) preload for the output channel. |
| [[LL_TIM_OC_EnableClear]] | Enable clearing the output channel on an external event. |
| [[LL_TIM_OC_EnableFast]] | Enable fast mode for the output channel. |
| [[LL_TIM_OC_EnablePreload]] | Enable compare register (TIMx_CCRx) preload for the output channel. |
| [[LL_TIM_OC_GetCompareCH1]] | Get compare value (TIMx_CCR1) set for output channel 1. |
| [[LL_TIM_OC_GetCompareCH2]] | Get compare value (TIMx_CCR2) set for output channel 2. |
| [[LL_TIM_OC_GetCompareCH3]] | Get compare value (TIMx_CCR3) set for output channel 3. |
| [[LL_TIM_OC_GetCompareCH4]] | Get compare value (TIMx_CCR4) set for output channel 4. |
| [[LL_TIM_OC_GetCompareCH5]] | Get compare value (TIMx_CCR5) set for output channel 5. |
| [[LL_TIM_OC_GetCompareCH6]] | Get compare value (TIMx_CCR6) set for output channel 6. |
| [[LL_TIM_OC_GetIdleState]] | Get the IDLE state of an output channel |
| [[LL_TIM_OC_GetMode]] | Get the output compare mode of an output channel. |
| [[LL_TIM_OC_GetPolarity]] | Get the polarity of an output channel. |
| [[LL_TIM_OC_Init]] | Configure the TIMx output channel. |
| [[LL_TIM_OC_IsEnabledClear]] | Indicates clearing the output channel on an external event is enabled for the output channel. |
| [[LL_TIM_OC_IsEnabledFast]] | Indicates whether fast mode is enabled for the output channel. |
| [[LL_TIM_OC_IsEnabledPreload]] | Indicates whether compare register (TIMx_CCRx) preload is enabled for the output channel. |
| [[LL_TIM_OC_SetCompareCH1]] | Set compare value for output channel 1 (TIMx_CCR1). |
| [[LL_TIM_OC_SetCompareCH2]] | Set compare value for output channel 2 (TIMx_CCR2). |
| [[LL_TIM_OC_SetCompareCH3]] | Set compare value for output channel 3 (TIMx_CCR3). |
| [[LL_TIM_OC_SetCompareCH4]] | Set compare value for output channel 4 (TIMx_CCR4). |
| [[LL_TIM_OC_SetCompareCH5]] | Set compare value for output channel 5 (TIMx_CCR5). |
| [[LL_TIM_OC_SetCompareCH6]] | Set compare value for output channel 6 (TIMx_CCR6). |
| [[LL_TIM_OC_SetDeadTime]] | Set the dead-time delay (delay inserted between the rising edge of the OCxREF signal and the rising edge of the Ocx and OCxN signals). |
| [[LL_TIM_OC_SetIdleState]] | Set the IDLE state of an output channel |
| [[LL_TIM_OC_SetMode]] | Define the behavior of the output reference signal OCxREF from which OCx and OCxN (when relevant) are derived. |
| [[LL_TIM_OC_SetPolarity]] | Set the polarity of an output channel. |
| [[LL_TIM_OC_StructInit]] | Set the fields of the TIMx output channel configuration data structure to their default values. |
| [[LL_TIM_SetAutoReload]] | Set the auto-reload value. |
| [[LL_TIM_SetBreakInputSourcePolarity]] | Set the polarity of the break signal for the timer break input. |
| [[LL_TIM_SetCH5CombinedChannels]] | Select on which reference signal the OC5REF is combined to. |
| [[LL_TIM_SetClockDivision]] | Set the division ratio between the timer clock and the sampling clock used by the dead-time generators (when supported) and the digital filters. |
| [[LL_TIM_SetClockSource]] | Set the clock source of the counter clock. |
| [[LL_TIM_SetCounter]] | Set the counter value. |
| [[LL_TIM_SetCounterMode]] | Set the timer counter counting mode. |
| [[LL_TIM_SetETRSource]] | Select the external trigger (ETR) input source. |
| [[LL_TIM_SetEncoderMode]] | Set the encoder interface mode. |
| [[LL_TIM_SetOCRefClearInputSource]] | Set the OCREF clear input source |
| [[LL_TIM_SetOffStates]] | Select the outputs off state (enabled v.s. disabled) in Idle and Run modes. |
| [[LL_TIM_SetOnePulseMode]] | Set one pulse mode (one shot v.s. repetitive). |
| [[LL_TIM_SetPrescaler]] | Set the prescaler value. |
| [[LL_TIM_SetRemap]] | Remap TIM inputs (input channel, internal/external triggers). |
| [[LL_TIM_SetRepetitionCounter]] | Set the repetition counter value. |
| [[LL_TIM_SetSlaveMode]] | Set the synchronization mode of a slave timer. |
| [[LL_TIM_SetTriggerInput]] | Set the selects the trigger input to be used to synchronize the counter. |
| [[LL_TIM_SetTriggerOutput]] | Set the trigger output (TRGO) used for timer synchronization . |
| [[LL_TIM_SetTriggerOutput2]] | Set the trigger output 2 (TRGO2) used for ADC synchronization . |
| [[LL_TIM_SetUpdateSource]] | Set update event source |
| [[LL_TIM_StructInit]] | Set the fields of the time base unit configuration data structure to their default values. |

## Related
- [[Timer]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
