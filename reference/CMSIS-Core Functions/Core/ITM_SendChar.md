---
tags: [reference, function, cmsis]
status: stub
gen: a2ca0d369ac4
---
# ITM_SendChar

**ITM Send Character**

```c
uint32_t ITM_SendChar(uint32_t ch);
```

Transmits a character via the ITM channel 0, and \li Just returns when no debugger is connected that has booked the output. \li Is blocking when a debugger is connected, but the previous character sent has not been transmitted.

## Parameters
- `ch`: Character to transmit. \returns Character to transmit.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
