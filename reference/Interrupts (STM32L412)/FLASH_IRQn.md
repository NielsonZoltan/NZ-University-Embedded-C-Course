---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 4b9b47cdae50
---
# FLASH_IRQn

**FLASH global Interrupt**

| | |
|---|---|
| IRQ number | `4` |
| Vector table entry | 20 |
| Handler | `FLASH_IRQHandler` |
| Peripherals | [[STM32L412 FLASH|FLASH]] |

## Using it
```c
NVIC_SetPriority(FLASH_IRQn, 5);
NVIC_EnableIRQ(FLASH_IRQn);

void FLASH_IRQHandler(void)
{
    // check and clear the peripheral's flag first
}
```

## Related
- [[Interrupt Service Routine]]
- [[NVIC]]
- [[Vector Table]]
- [[STM32L412 Interrupt List]]

## My notes


## Sources
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
