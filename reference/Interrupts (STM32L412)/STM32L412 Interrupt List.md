---
tags: [reference, index, interrupt, stm32l412]
status: stub
gen: c00b2b6c19f4
---
# STM32L412 Interrupt List

All interrupt numbers (`IRQn_Type`) on the STM32L412. Negative numbers are Cortex-M core exceptions.

| IRQn | Name | Description |
|---|---|---|
| `-14` | [[NonMaskableInt_IRQn]] | 2 Cortex-M4 Non Maskable Interrupt |
| `-13` | [[HardFault_IRQn]] | 3 Cortex-M4 Hard Fault Interrupt |
| `-12` | [[MemoryManagement_IRQn]] | 4 Cortex-M4 Memory Management Interrupt |
| `-11` | [[BusFault_IRQn]] | 5 Cortex-M4 Bus Fault Interrupt |
| `-10` | [[UsageFault_IRQn]] | 6 Cortex-M4 Usage Fault Interrupt |
| `-5` | [[SVCall_IRQn]] | 11 Cortex-M4 SV Call Interrupt |
| `-4` | [[DebugMonitor_IRQn]] | 12 Cortex-M4 Debug Monitor Interrupt |
| `-2` | [[PendSV_IRQn]] | 14 Cortex-M4 Pend SV Interrupt |
| `-1` | [[SysTick_IRQn]] | 15 Cortex-M4 System Tick Interrupt |
| `0` | [[WWDG_IRQn]] | Window WatchDog Interrupt |
| `1` | [[PVD_PVM_IRQn]] | PVD/PVM1/PVM3/PVM4 through EXTI Line detection Interrupts |
| `2` | [[TAMP_STAMP_IRQn]] | Tamper and TimeStamp interrupts through the EXTI line |
| `3` | [[RTC_WKUP_IRQn]] | RTC Wakeup interrupt through the EXTI line |
| `4` | [[FLASH_IRQn]] | FLASH global Interrupt |
| `5` | [[RCC_IRQn]] | RCC global Interrupt |
| `6` | [[EXTI0_IRQn]] | EXTI Line0 Interrupt |
| `7` | [[EXTI1_IRQn]] | EXTI Line1 Interrupt |
| `8` | [[EXTI2_IRQn]] | EXTI Line2 Interrupt |
| `9` | [[EXTI3_IRQn]] | EXTI Line3 Interrupt |
| `10` | [[EXTI4_IRQn]] | EXTI Line4 Interrupt |
| `11` | [[DMA1_Channel1_IRQn]] | DMA1 Channel 1 global Interrupt |
| `12` | [[DMA1_Channel2_IRQn]] | DMA1 Channel 2 global Interrupt |
| `13` | [[DMA1_Channel3_IRQn]] | DMA1 Channel 3 global Interrupt |
| `14` | [[DMA1_Channel4_IRQn]] | DMA1 Channel 4 global Interrupt |
| `15` | [[DMA1_Channel5_IRQn]] | DMA1 Channel 5 global Interrupt |
| `16` | [[DMA1_Channel6_IRQn]] | DMA1 Channel 6 global Interrupt |
| `17` | [[DMA1_Channel7_IRQn]] | DMA1 Channel 7 global Interrupt |
| `18` | [[ADC1_2_IRQn]] | ADC1, ADC2 SAR global Interrupts |
| `23` | [[EXTI9_5_IRQn]] | External Line[9:5] Interrupts |
| `24` | [[TIM1_BRK_TIM15_IRQn]] | TIM1 Break interrupt and TIM15 global interrupt |
| `25` | [[TIM1_UP_TIM16_IRQn]] | TIM1 Update Interrupt and TIM16 global interrupt |
| `26` | [[TIM1_TRG_COM_IRQn]] | TIM1 Trigger and Commutation Interrupt |
| `27` | [[TIM1_CC_IRQn]] | TIM1 Capture Compare Interrupt |
| `28` | [[TIM2_IRQn]] | TIM2 global Interrupt |
| `31` | [[I2C1_EV_IRQn]] | I2C1 Event Interrupt |
| `32` | [[I2C1_ER_IRQn]] | I2C1 Error Interrupt |
| `33` | [[I2C2_EV_IRQn]] | I2C2 Event Interrupt |
| `34` | [[I2C2_ER_IRQn]] | I2C2 Error Interrupt |
| `35` | [[SPI1_IRQn]] | SPI1 global Interrupt |
| `36` | [[SPI2_IRQn]] | SPI2 global Interrupt |
| `37` | [[USART1_IRQn]] | USART1 global Interrupt |
| `38` | [[USART2_IRQn]] | USART2 global Interrupt |
| `39` | [[USART3_IRQn]] | USART3 global Interrupt |
| `40` | [[EXTI15_10_IRQn]] | External Line[15:10] Interrupts |
| `41` | [[RTC_Alarm_IRQn]] | RTC Alarm (A and B) through EXTI Line Interrupt |
| `54` | [[TIM6_IRQn]] | TIM6 global interrupt |
| `56` | [[DMA2_Channel1_IRQn]] | DMA2 Channel 1 global Interrupt |
| `57` | [[DMA2_Channel2_IRQn]] | DMA2 Channel 2 global Interrupt |
| `58` | [[DMA2_Channel3_IRQn]] | DMA2 Channel 3 global Interrupt |
| `59` | [[DMA2_Channel4_IRQn]] | DMA2 Channel 4 global Interrupt |
| `60` | [[DMA2_Channel5_IRQn]] | DMA2 Channel 5 global Interrupt |
| `64` | [[COMP_IRQn]] | COMP1 Interrupt |
| `65` | [[LPTIM1_IRQn]] | LP TIM1 interrupt |
| `66` | [[LPTIM2_IRQn]] | LP TIM2 interrupt |
| `67` | [[USB_IRQn]] | USB event Interrupt |
| `68` | [[DMA2_Channel6_IRQn]] | DMA2 Channel 6 global interrupt |
| `69` | [[DMA2_Channel7_IRQn]] | DMA2 Channel 7 global interrupt |
| `70` | [[LPUART1_IRQn]] | LP UART1 interrupt |
| `71` | [[QUADSPI_IRQn]] | Quad SPI global interrupt |
| `72` | [[I2C3_EV_IRQn]] | I2C3 event interrupt |
| `73` | [[I2C3_ER_IRQn]] | I2C3 error interrupt |
| `77` | [[TSC_IRQn]] | Touch Sense Controller global interrupt |
| `80` | [[RNG_IRQn]] | RNG global interrupt |
| `81` | [[FPU_IRQn]] | FPU global interrupt |
| `82` | [[CRS_IRQn]] | CRS global interrupt |

## Related
- [[NVIC]]
- [[Vector Table]]
- [[Exception (Cortex-M)]]

## My notes


## Sources
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
