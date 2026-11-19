---
tags: [reference, interrupt, stm32l412]
status: stub
gen: dd50f84f7ec3
---
# USB_IRQn

**USB event Interrupt**

| | |
|---|---|
| IRQ number | `67` |
| Vector table entry | 83 |
| Handler | `USB_IRQHandler` |

## Using it
```c
NVIC_SetPriority(USB_IRQn, 5);
NVIC_EnableIRQ(USB_IRQn);

void USB_IRQHandler(void)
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
