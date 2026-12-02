---
tags: [reference, interrupt, stm32l412]
status: stub
gen: 24544ef88d09
---
# WWDG_IRQn

**Window WatchDog Interrupt**

| | |
|---|---|
| IRQ number | `0` |
| Vector table entry | 16 |
| Handler | `WWDG_IRQHandler` |
| Peripherals | [[STM32L412 WWDG|WWDG]] |

## Using it
```c
NVIC_SetPriority(WWDG_IRQn, 5);
NVIC_EnableIRQ(WWDG_IRQn);

void WWDG_IRQHandler(void)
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
