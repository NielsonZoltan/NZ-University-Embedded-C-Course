---
tags: [reference, function, hal, module-tim]
status: stub
gen: c2eddfd322b2
---
# HAL_TIM_RegisterCallback

**Register a User TIM callback to be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_TIM_RegisterCallback(TIM_HandleTypeDef *htim, HAL_TIM_CallbackIDTypeDef CallbackID, pTIM_CallbackTypeDef pCallback);
```

## Parameters
- `htim`: tim handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_TIM_BASE_MSPINIT_CB_ID Base MspInit Callback ID HAL_TIM_BASE_MSPDEINIT_CB_ID Base MspDeInit Callback ID HAL_TIM_IC_MSPINIT_CB_ID IC MspInit Callback ID HAL_TIM_IC_MSPDEINIT_CB_ID IC MspDeInit Callback ID HAL_TIM_OC_MSPINIT_CB_ID OC MspInit Callback ID HAL_TIM_OC_MSPDEINIT_CB_ID OC MspDeInit Callback ID HAL_TIM_PWM_MSPINIT_CB_ID PWM MspInit Callback ID HAL_TIM_PWM_MSPDEINIT_CB_ID PWM MspDeInit Callback ID HAL_TIM_ONE_PULSE_MSPINIT_CB_ID One Pulse MspInit Callback ID HAL_TIM_ONE_PULSE_MSPDEINIT_CB_ID One Pulse MspDeInit Callback ID HAL_TIM_ENCODER_MSPINIT_CB_ID Encoder MspInit Callback ID HAL_TIM_ENCODER_MSPDEINIT_CB_ID Encoder MspDeInit Callback ID HAL_TIM_HALL_SENSOR_MSPINIT_CB_ID Hall Sensor MspInit Callback ID HAL_TIM_HALL_SENSOR_MSPDEINIT_CB_ID Hall Sensor MspDeInit Callback ID HAL_TIM_PERIOD_ELAPSED_CB_ID Period Elapsed Callback ID HAL_TIM_PERIOD_ELAPSED_HALF_CB_ID Period Elapsed half complete Callback ID HAL_TIM_TRIGGER_CB_ID Trigger Callback ID HAL_TIM_TRIGGER_HALF_CB_ID Trigger half complete Callback ID HAL_TIM_IC_CAPTURE_CB_ID Input Capture Callback ID HAL_TIM_IC_CAPTURE_HALF_CB_ID Input Capture half complete Callback ID HAL_TIM_OC_DELAY_ELAPSED_CB_ID Output Compare Delay Elapsed Callback ID HAL_TIM_PWM_PULSE_FINISHED_CB_ID PWM Pulse Finished Callback ID HAL_TIM_PWM_PULSE_FINISHED_HALF_CB_ID PWM Pulse Finished half complete Callback ID HAL_TIM_ERROR_CB_ID Error Callback ID HAL_TIM_COMMUTATION_CB_ID Commutation Callback ID HAL_TIM_COMMUTATION_HALF_CB_ID Commutation half complete Callback ID HAL_TIM_BREAK_CB_ID Break Callback ID HAL_TIM_BREAK2_CB_ID Break2 Callback ID
- `pCallback`: pointer to the callback function

## Returns
status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
