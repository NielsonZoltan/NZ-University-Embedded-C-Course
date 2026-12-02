---
tags: [index, timers]
status: index
gen: 2ea7543137f3
---
# Timers and PWM - Index

Counting time and making waveforms in hardware. Module 4 of the course, and the foundation of the motor control course.

## Timer basics
- [[Timer]]: A hardware counter clocked by a known frequency, used to measure time, generate interrupts and make waveforms
- [[Timer Clock]]: The clock feeding a timer, from APB; doubled when the APB prescaler isn't 1
- [[Timer Prescaler]]: Divides the timer clock: the counter ticks at f_clk / (PSC + 1)
- [[Auto-Reload Register]]: The value the counter counts up to before it rolls over: the period is ARR + 1 ticks
- [[Counter Register]]: The timer's current count
- [[Update Event]]: The event when the counter overflows or underflows; it can raise an interrupt and reload preloaded registers
- [[Update Interrupt]]: The interrupt fired by the update event, for periodic tasks
- [[Periodic Interrupt]]: An interrupt at a fixed rate from a timer: the heartbeat of many firmware designs
- [[Timer Frequency Formula]]: f_update = f_clk / ((PSC + 1) × (ARR + 1))
- [[Counting Mode]]: Up, down, or centre-aligned (up then down)
- [[Centre-Aligned Mode]]: The counter counts up then down, giving symmetric PWM
- [[One-Pulse Mode]]: The timer runs one period and stops: a hardware one-shot
- [[Preload Register]]: A shadow copy of ARR or CCR that is loaded only at the update event, so changes don't glitch the output
- [[Basic Timer]]: A timer with only counting and update events (TIM6), often used to trigger the DAC or ADC
- [[General-Purpose Timer]]: A timer with capture/compare channels (TIM2, TIM15, TIM16)
- [[Advanced-Control Timer]]: A timer with complementary outputs, dead time and break input for motor control (TIM1)
- [[Low-Power Timer]]: LPTIM: a timer that keeps running in Stop mode from the LSE or LSI
- [[SysTick Timer]]: The core's 24-bit timer, used for the 1 ms system tick
- [[HAL Tick]]: HAL's 1 ms counter, driven by SysTick, behind HAL_GetTick and HAL_Delay
- [[Timebase]]: The source of the system's notion of time: SysTick, a timer, or an RTOS tick

## Capture and compare
- [[Capture Compare Channel]]: One of a timer's channels, used either to capture the count on an edge or to compare it and drive an output
- [[Capture Compare Register]]: The register a channel compares against (output) or copies the count into (input)
- [[Input Capture]]: Latching the counter value on an input edge, to measure a period, frequency or pulse width
- [[Output Compare]]: Changing an output (or raising an interrupt) when the counter equals CCR
- [[Frequency Measurement]]: Measuring a signal's frequency by counting edges or timing periods with input capture
- [[Pulse Width Measurement]]: Timing how long a pulse lasts with two captures (rising then falling)
- [[PWM Input Mode]]: A timer mode that captures period and duty cycle of an incoming PWM at once
- [[Encoder Mode]]: A timer mode that counts quadrature encoder pulses directly, up or down
- [[Quadrature Encoder Interface]]: Two signals 90° apart whose order gives direction; counting their edges gives position
- [[Timer Synchronisation]]: Chaining timers so one triggers or gates another
- [[Trigger Output]]: A timer's output event that can start an ADC conversion or another timer

## PWM
- [[PWM]]: A fixed-frequency square wave whose duty cycle sets an average value: LED brightness, motor speed
- [[PWM Mode]]: Output compare mode where the output is high while CNT < CCR (mode 1)
- [[PWM Resolution]]: The number of distinct duty-cycle steps: ARR + 1
- [[PWM Frequency]]: The repetition rate of a PWM signal, set by PSC and ARR
- [[Complementary Outputs]]: A channel and its inverted twin (CH1, CH1N) for driving the two switches of a half-bridge
- [[Dead Time]]: A gap where both complementary outputs are off, so the two switches of a leg are never on together
- [[Shoot-Through]]: Both switches of a half-bridge on at once, shorting the supply
- [[Break Input]]: A timer input that instantly forces its outputs to a safe state on a fault
- [[Servo Control]]: Hobby servos take a 50 Hz pulse of 1-2 ms whose width sets the angle
- [[Software Timer]]: A timer implemented in software on top of one hardware tick
- [[Delay Loop]]: A busy loop for a crude delay
- [[Non-Blocking Delay]]: Checking elapsed time (now - start) instead of waiting, so other work continues
- [[Timer Wraparound Arithmetic]]: elapsed = now - start with unsigned types gives the right answer even across a counter wrap

## Related
- [[Firmware - Map]]
