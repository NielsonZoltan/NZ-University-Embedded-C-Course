---
tags: [index, analog]
status: index
gen: 0423d9d23145
---
# Analog Peripherals - Index

Turning voltages into numbers and back. Module 6 of the course.

## ADC
- [[ADC]]: Converts a voltage into a number
- [[SAR ADC]]: Successive-approximation ADC: finds the value one bit at a time with a comparator and a DAC
- [[Sigma-Delta ADC]]: An ADC that oversamples with a 1-bit modulator and filters: high resolution, lower speed
- [[ADC Resolution]]: The number of bits: 12 bits gives 4096 steps; one LSB is Vref / 4096
- [[ADC Reference Voltage]]: The voltage that full scale corresponds to
- [[VREFINT]]: The internal reference voltage channel, used to work out the real VDDA
- [[ADC Raw to Volts]]: volts = raw × Vref / 4096 for a 12-bit ADC: widen to 32 bits before multiplying
- [[ADC Channel]]: One analog input the ADC can select
- [[ADC Sample Time]]: How long the ADC's sampling capacitor connects to the input
- [[ADC Conversion Time]]: Sample time plus about 12.5 cycles for 12 bits
- [[Single Conversion Mode]]: The ADC converts once and stops
- [[Continuous Conversion Mode]]: The ADC converts over and over
- [[Scan Mode]]: Converting a sequence of channels one after another
- [[Regular and Injected Channels]]: Regular: the normal sequence
- [[ADC Trigger]]: What starts a conversion: software, or a hardware event like a timer TRGO
- [[ADC Calibration]]: A self-calibration run before use to remove offset error
- [[End of Conversion]]: The flag (and optional interrupt) saying a conversion result is ready
- [[ADC Overrun]]: A new result arriving before the old one was read
- [[Oversampling]]: Taking many samples and averaging to reduce noise and gain resolution
- [[Differential Input]]: Measuring the difference between two pins instead of against ground
- [[Internal Temperature Sensor]]: An ADC channel connected to an on-chip temperature sensor; rough, needs calibration values
- [[ADC Input Scaling]]: Using a divider or amplifier so a signal fits within 0-Vref
- [[Anti-Aliasing Filter]]: A low-pass filter before the ADC removing frequencies above half the sample rate
- [[Quantisation]]: Rounding a continuous voltage to the nearest ADC step
- [[Quantisation Error]]: The rounding error of quantisation: up to ±½ LSB
- [[ADC Accuracy Terms]]: Offset, gain error, INL and DNL: how a real ADC differs from an ideal one
- [[ENOB]]: The resolution an ADC actually achieves once noise and distortion are counted

## DAC and analog parts
- [[DAC]]: Converts a number into a voltage
- [[PWM as DAC]]: Filtering a PWM signal with an RC low-pass to get a crude analog voltage
- [[DAC Waveform Generation]]: Feeding a DAC from a table with DMA and a timer trigger to make sine or ramp waves
- [[Analog Comparator]]: Compares two voltages and outputs a digital result; can wake the MCU or trip a timer break
- [[Hysteresis]]: A gap between the switch-on and switch-off thresholds that stops chatter on noisy signals
- [[Op-Amp Peripheral]]: The STM32L412's built-in op-amp, configurable as a follower or a gain amplifier
- [[Programmable Gain Amplifier]]: An amplifier whose gain is set in software
- [[Touch Sensing Controller]]: STM32 peripheral measuring capacitance changes for touch buttons and sliders
- [[Analog Ground]]: A clean ground reference for analog circuits, kept away from noisy digital currents
- [[VDDA]]: The analog supply pin for the ADC and comparators

## Related
- [[Firmware - Map]]
