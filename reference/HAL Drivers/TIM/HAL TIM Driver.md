---
tags: [reference, index, hal, module-tim]
status: stub
gen: 6e4529e018c1
---
# HAL TIM Driver

ST's high-level **HAL** driver for TIM. Source files: `stm32l4xx_hal_tim*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_TIMEx_Break2Callback]] | Break2 detection callback in non blocking mode |
| [[HAL_TIMEx_BreakCallback]] | Break detection callback in non-blocking mode |
| [[HAL_TIMEx_CommutCallback]] | Commutation callback in non-blocking mode |
| [[HAL_TIMEx_CommutHalfCpltCallback]] | Commutation half complete callback in non-blocking mode |
| [[HAL_TIMEx_ConfigBreakDeadTime]] | Configures the Break feature, dead time, Lock level, OSSI/OSSR State and the AOE(automatic output enable). |
| [[HAL_TIMEx_ConfigBreakInput]] | Configures the break input source. |
| [[HAL_TIMEx_ConfigCommutEvent]] | Configure the TIM commutation event sequence. |
| [[HAL_TIMEx_ConfigCommutEvent_DMA]] | Configure the TIM commutation event sequence with DMA. |
| [[HAL_TIMEx_ConfigCommutEvent_IT]] | Configure the TIM commutation event sequence with interrupt. |
| [[HAL_TIMEx_GetChannelNState]] | Return actual state of the TIM complementary channel. |
| [[HAL_TIMEx_GroupChannel5]] | Group channel 5 and channel 1, 2 or 3 |
| [[HAL_TIMEx_HallSensor_DeInit]] | DeInitializes the TIM Hall Sensor interface |
| [[HAL_TIMEx_HallSensor_GetState]] | Return the TIM Hall Sensor interface handle state. |
| [[HAL_TIMEx_HallSensor_Init]] | Initializes the TIM Hall Sensor Interface and initialize the associated handle. |
| [[HAL_TIMEx_HallSensor_MspDeInit]] | DeInitializes TIM Hall Sensor MSP. |
| [[HAL_TIMEx_HallSensor_MspInit]] | Initializes the TIM Hall Sensor MSP. |
| [[HAL_TIMEx_HallSensor_Start]] | Starts the TIM Hall Sensor Interface. |
| [[HAL_TIMEx_HallSensor_Start_DMA]] | Starts the TIM Hall Sensor Interface in DMA mode. |
| [[HAL_TIMEx_HallSensor_Start_IT]] | Starts the TIM Hall Sensor Interface in interrupt mode. |
| [[HAL_TIMEx_HallSensor_Stop]] | Stops the TIM Hall sensor Interface. |
| [[HAL_TIMEx_HallSensor_Stop_DMA]] | Stops the TIM Hall Sensor Interface in DMA mode. |
| [[HAL_TIMEx_HallSensor_Stop_IT]] | Stops the TIM Hall Sensor Interface in interrupt mode. |
| [[HAL_TIMEx_MasterConfigSynchronization]] | Configures the TIM in master mode. |
| [[HAL_TIMEx_OCN_Start]] | Starts the TIM Output Compare signal generation on the complementary output. |
| [[HAL_TIMEx_OCN_Start_DMA]] | Starts the TIM Output Compare signal generation in DMA mode on the complementary output. |
| [[HAL_TIMEx_OCN_Start_IT]] | Starts the TIM Output Compare signal generation in interrupt mode on the complementary output. |
| [[HAL_TIMEx_OCN_Stop]] | Stops the TIM Output Compare signal generation on the complementary output. |
| [[HAL_TIMEx_OCN_Stop_DMA]] | Stops the TIM Output Compare signal generation in DMA mode on the complementary output. |
| [[HAL_TIMEx_OCN_Stop_IT]] | Stops the TIM Output Compare signal generation in interrupt mode on the complementary output. |
| [[HAL_TIMEx_OnePulseN_Start]] | Starts the TIM One Pulse signal generation on the complementary output. |
| [[HAL_TIMEx_OnePulseN_Start_IT]] | Starts the TIM One Pulse signal generation in interrupt mode on the complementary channel. |
| [[HAL_TIMEx_OnePulseN_Stop]] | Stops the TIM One Pulse signal generation on the complementary output. |
| [[HAL_TIMEx_OnePulseN_Stop_IT]] | Stops the TIM One Pulse signal generation in interrupt mode on the complementary channel. |
| [[HAL_TIMEx_PWMN_Start]] | Starts the PWM signal generation on the complementary output. |
| [[HAL_TIMEx_PWMN_Start_DMA]] | Starts the TIM PWM signal generation in DMA mode on the complementary output |
| [[HAL_TIMEx_PWMN_Start_IT]] | Starts the PWM signal generation in interrupt mode on the complementary output. |
| [[HAL_TIMEx_PWMN_Stop]] | Stops the PWM signal generation on the complementary output. |
| [[HAL_TIMEx_PWMN_Stop_DMA]] | Stops the TIM PWM signal generation in DMA mode on the complementary output |
| [[HAL_TIMEx_PWMN_Stop_IT]] | Stops the PWM signal generation in interrupt mode on the complementary output. |
| [[HAL_TIMEx_RemapConfig]] | Configures the TIMx Remapping input capabilities. |
| [[HAL_TIM_Base_DeInit]] | DeInitializes the TIM Base peripheral |
| [[HAL_TIM_Base_GetState]] | Return the TIM Base handle state. |
| [[HAL_TIM_Base_Init]] | Initializes the TIM Time base Unit according to the specified parameters in the TIM_HandleTypeDef and initialize the associated handle. |
| [[HAL_TIM_Base_MspDeInit]] | DeInitializes TIM Base MSP. |
| [[HAL_TIM_Base_MspInit]] | Initializes the TIM Base MSP. |
| [[HAL_TIM_Base_Start]] | Starts the TIM Base generation. |
| [[HAL_TIM_Base_Start_DMA]] | Starts the TIM Base generation in DMA mode. |
| [[HAL_TIM_Base_Start_IT]] | Starts the TIM Base generation in interrupt mode. |
| [[HAL_TIM_Base_Stop]] | Stops the TIM Base generation. |
| [[HAL_TIM_Base_Stop_DMA]] | Stops the TIM Base generation in DMA mode. |
| [[HAL_TIM_Base_Stop_IT]] | Stops the TIM Base generation in interrupt mode. |
| [[HAL_TIM_ConfigClockSource]] | Configures the clock source to be used |
| [[HAL_TIM_ConfigOCrefClear]] | Configures the OCRef clear feature |
| [[HAL_TIM_ConfigTI1Input]] | Selects the signal connected to the TI1 input: direct from CH1_input or a XOR combination between CH1_input, CH2_input & CH3_input |
| [[HAL_TIM_DMABurstState]] | Return actual state of a DMA burst operation. |
| [[HAL_TIM_DMABurst_MultiReadStart]] | Configure the DMA Burst to transfer Data from the TIM peripheral to the memory |
| [[HAL_TIM_DMABurst_MultiWriteStart]] | Configure the DMA Burst to transfer multiple Data from the memory to the TIM peripheral |
| [[HAL_TIM_DMABurst_ReadStart]] | Configure the DMA Burst to transfer Data from the TIM peripheral to the memory |
| [[HAL_TIM_DMABurst_ReadStop]] | Stop the DMA burst reading |
| [[HAL_TIM_DMABurst_WriteStart]] | Configure the DMA Burst to transfer Data from the memory to the TIM peripheral |
| [[HAL_TIM_DMABurst_WriteStop]] | Stops the TIM DMA Burst mode |
| [[HAL_TIM_Encoder_DeInit]] | DeInitializes the TIM Encoder interface |
| [[HAL_TIM_Encoder_GetState]] | Return the TIM Encoder Mode handle state. |
| [[HAL_TIM_Encoder_Init]] | Initializes the TIM Encoder Interface and initialize the associated handle. |
| [[HAL_TIM_Encoder_MspDeInit]] | DeInitializes TIM Encoder Interface MSP. |
| [[HAL_TIM_Encoder_MspInit]] | Initializes the TIM Encoder Interface MSP. |
| [[HAL_TIM_Encoder_Start]] | Starts the TIM Encoder Interface. |
| [[HAL_TIM_Encoder_Start_DMA]] | Starts the TIM Encoder Interface in DMA mode. |
| [[HAL_TIM_Encoder_Start_IT]] | Starts the TIM Encoder Interface in interrupt mode. |
| [[HAL_TIM_Encoder_Stop]] | Stops the TIM Encoder Interface. |
| [[HAL_TIM_Encoder_Stop_DMA]] | Stops the TIM Encoder Interface in DMA mode. |
| [[HAL_TIM_Encoder_Stop_IT]] | Stops the TIM Encoder Interface in interrupt mode. |
| [[HAL_TIM_ErrorCallback]] | Timer error callback in non-blocking mode |
| [[HAL_TIM_GenerateEvent]] | Generate a software event |
| [[HAL_TIM_GetActiveChannel]] | Return the TIM Encoder Mode handle state. |
| [[HAL_TIM_GetChannelState]] | Return actual state of the TIM channel. |
| [[HAL_TIM_IC_CaptureCallback]] | Input Capture callback in non-blocking mode |
| [[HAL_TIM_IC_CaptureHalfCpltCallback]] | Input Capture half complete callback in non-blocking mode |
| [[HAL_TIM_IC_ConfigChannel]] | Initializes the TIM Input Capture Channels according to the specified parameters in the TIM_IC_InitTypeDef. |
| [[HAL_TIM_IC_DeInit]] | DeInitializes the TIM peripheral |
| [[HAL_TIM_IC_GetState]] | Return the TIM Input Capture handle state. |
| [[HAL_TIM_IC_Init]] | Initializes the TIM Input Capture Time base according to the specified parameters in the TIM_HandleTypeDef and initializes the associated handle. |
| [[HAL_TIM_IC_MspDeInit]] | DeInitializes TIM Input Capture MSP. |
| [[HAL_TIM_IC_MspInit]] | Initializes the TIM Input Capture MSP. |
| [[HAL_TIM_IC_Start]] | Starts the TIM Input Capture measurement. |
| [[HAL_TIM_IC_Start_DMA]] | Starts the TIM Input Capture measurement in DMA mode. |
| [[HAL_TIM_IC_Start_IT]] | Starts the TIM Input Capture measurement in interrupt mode. |
| [[HAL_TIM_IC_Stop]] | Stops the TIM Input Capture measurement. |
| [[HAL_TIM_IC_Stop_DMA]] | Stops the TIM Input Capture measurement in DMA mode. |
| [[HAL_TIM_IC_Stop_IT]] | Stops the TIM Input Capture measurement in interrupt mode. |
| [[HAL_TIM_IRQHandler]] | This function handles TIM interrupts requests. |
| [[HAL_TIM_OC_ConfigChannel]] | Initializes the TIM Output Compare Channels according to the specified parameters in the TIM_OC_InitTypeDef. |
| [[HAL_TIM_OC_DeInit]] | DeInitializes the TIM peripheral |
| [[HAL_TIM_OC_DelayElapsedCallback]] | Output Compare callback in non-blocking mode |
| [[HAL_TIM_OC_GetState]] | Return the TIM OC handle state. |
| [[HAL_TIM_OC_Init]] | Initializes the TIM Output Compare according to the specified parameters in the TIM_HandleTypeDef and initializes the associated handle. |
| [[HAL_TIM_OC_MspDeInit]] | DeInitializes TIM Output Compare MSP. |
| [[HAL_TIM_OC_MspInit]] | Initializes the TIM Output Compare MSP. |
| [[HAL_TIM_OC_Start]] | Starts the TIM Output Compare signal generation. |
| [[HAL_TIM_OC_Start_DMA]] | Starts the TIM Output Compare signal generation in DMA mode. |
| [[HAL_TIM_OC_Start_IT]] | Starts the TIM Output Compare signal generation in interrupt mode. |
| [[HAL_TIM_OC_Stop]] | Stops the TIM Output Compare signal generation. |
| [[HAL_TIM_OC_Stop_DMA]] | Stops the TIM Output Compare signal generation in DMA mode. |
| [[HAL_TIM_OC_Stop_IT]] | Stops the TIM Output Compare signal generation in interrupt mode. |
| [[HAL_TIM_OnePulse_ConfigChannel]] | Initializes the TIM One Pulse Channels according to the specified parameters in the TIM_OnePulse_InitTypeDef. |
| [[HAL_TIM_OnePulse_DeInit]] | DeInitializes the TIM One Pulse |
| [[HAL_TIM_OnePulse_GetState]] | Return the TIM One Pulse Mode handle state. |
| [[HAL_TIM_OnePulse_Init]] | Initializes the TIM One Pulse Time Base according to the specified parameters in the TIM_HandleTypeDef and initializes the associated handle. |
| [[HAL_TIM_OnePulse_MspDeInit]] | DeInitializes TIM One Pulse MSP. |
| [[HAL_TIM_OnePulse_MspInit]] | Initializes the TIM One Pulse MSP. |
| [[HAL_TIM_OnePulse_Start]] | Starts the TIM One Pulse signal generation. |
| [[HAL_TIM_OnePulse_Start_IT]] | Starts the TIM One Pulse signal generation in interrupt mode. |
| [[HAL_TIM_OnePulse_Stop]] | Stops the TIM One Pulse signal generation. |
| [[HAL_TIM_OnePulse_Stop_IT]] | Stops the TIM One Pulse signal generation in interrupt mode. |
| [[HAL_TIM_PWM_ConfigChannel]] | Initializes the TIM PWM channels according to the specified parameters in the TIM_OC_InitTypeDef. |
| [[HAL_TIM_PWM_DeInit]] | DeInitializes the TIM peripheral |
| [[HAL_TIM_PWM_GetState]] | Return the TIM PWM handle state. |
| [[HAL_TIM_PWM_Init]] | Initializes the TIM PWM Time Base according to the specified parameters in the TIM_HandleTypeDef and initializes the associated handle. |
| [[HAL_TIM_PWM_MspDeInit]] | DeInitializes TIM PWM MSP. |
| [[HAL_TIM_PWM_MspInit]] | Initializes the TIM PWM MSP. |
| [[HAL_TIM_PWM_PulseFinishedCallback]] | PWM Pulse finished callback in non-blocking mode |
| [[HAL_TIM_PWM_PulseFinishedHalfCpltCallback]] | PWM Pulse finished half complete callback in non-blocking mode |
| [[HAL_TIM_PWM_Start]] | Starts the PWM signal generation. |
| [[HAL_TIM_PWM_Start_DMA]] | Starts the TIM PWM signal generation in DMA mode. |
| [[HAL_TIM_PWM_Start_IT]] | Starts the PWM signal generation in interrupt mode. |
| [[HAL_TIM_PWM_Stop]] | Stops the PWM signal generation. |
| [[HAL_TIM_PWM_Stop_DMA]] | Stops the TIM PWM signal generation in DMA mode. |
| [[HAL_TIM_PWM_Stop_IT]] | Stops the PWM signal generation in interrupt mode. |
| [[HAL_TIM_PeriodElapsedCallback]] | Period elapsed callback in non-blocking mode |
| [[HAL_TIM_PeriodElapsedHalfCpltCallback]] | Period elapsed half complete callback in non-blocking mode |
| [[HAL_TIM_ReadCapturedValue]] | Read the captured value from Capture Compare unit |
| [[HAL_TIM_RegisterCallback]] | Register a User TIM callback to be used instead of the weak predefined callback |
| [[HAL_TIM_SlaveConfigSynchro]] | Configures the TIM in Slave mode |
| [[HAL_TIM_SlaveConfigSynchro_IT]] | Configures the TIM in Slave mode in interrupt mode |
| [[HAL_TIM_TriggerCallback]] | Hall Trigger detection callback in non-blocking mode |
| [[HAL_TIM_TriggerHalfCpltCallback]] | Hall Trigger detection half complete callback in non-blocking mode |
| [[HAL_TIM_UnRegisterCallback]] | Unregister a TIM callback TIM callback is redirected to the weak predefined callback |

## Related
- [[Timer]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
