---
tags: [concept, numbers, group-representation]
status: seed
---
# Fixed-Point Arithmetic

## The idea
Storing fractions as scaled integers (e.g. millivolts, or Q15). Fast and deterministic on MCUs without an FPU.

You pick a scale and keep it in your head (and in the variable name). 3.3 V becomes `3300` mV;
a gain of 0.75 becomes `24576` in Q15 (0.75 × 32768). The maths is all integer, and you divide or
shift by the scale at the end.

Two rules:
1. **Widen before you multiply.** `raw * 3300` overflows 16 bits; `(uint32_t)raw * 3300` doesn't.
2. **Multiply before you divide.** `3 / 4 * 100` is 0; `3 * 100 / 4` is 75.

```c
// 12-bit ADC, 3.3 V reference -> millivolts, no floats
uint16_t adc_to_mv(uint16_t raw) {
    return (uint16_t)(((uint32_t)raw * 3300u) / 4096u);  // one step is Vref / 4096
}
```

## Why it matters
- Some MCUs (Cortex-M0+, many small parts) have no FPU, so floats are slow software routines.
- Integer maths takes a fixed number of cycles, which matters in control loops and ISRs.
- You know exactly how big the error is (one count of your scale).

## In our designs
- The STM32L412 does have a single-precision FPU, so `float` is cheap there. Fixed point still
  shows up in ADC scaling, in protocol fields ("temperature in 0.01 °C units"), and in code meant
  to run on smaller parts.
- Module 2 exercise 4 (`adc_to_mv`, and result 7 "mv=1650 wrong=2") is this exact trap.
- Motor-control code often uses Q15/Q31 (CMSIS-DSP has `q15_t`, `q31_t`), which leads on to the
  motor control course.

## Related
- [[Q Format]]
- [[Floating Point]]
- [[Number Systems and Data - Index]]

## Check yourself
- Why does `uint16_t raw = 2048; uint16_t mv = raw * 3300 / 4096;` give the wrong answer when computed in 16 bits?
- What is 0.5 in Q15? What is −1.0?
- In `adc_to_mv`, should you divide by 4095 or 4096? Argue both sides.

## My notes


## Sources
- Integer promotion and conversions that cause the overflow: ISO/IEC 9899:2011 (C11) 6.3.1.1, 6.3.1.8.
- Q formats: general practice, not checked against a source.
- Module 2 exercise 4: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
