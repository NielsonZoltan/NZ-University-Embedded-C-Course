---
tags: [index, dsp]
status: index
gen: cb755aae67a2
---
# Signal Processing and Control - Index

Cleaning up sensor data and controlling things with feedback. Bridges into the motor control course.

## Sampling
- [[Sampling]]: Measuring a signal at regular intervals
- [[Sample Rate]]: Samples per second
- [[Nyquist Frequency]]: Half the sample rate: the highest frequency that can be represented
- [[Aliasing]]: Frequencies above Nyquist folding down and appearing as false lower frequencies
- [[Signal-to-Noise Ratio]]: How much stronger the signal is than the noise, in dB

## Filters
- [[Digital Filter]]: Software that modifies a sampled signal, e.g
- [[Moving Average Filter]]: The average of the last N samples
- [[Exponential Moving Average]]: y += α(x - y): a one-line low-pass filter with no buffer
- [[Median Filter]]: The median of the last N samples
- [[FIR Filter]]: Finite impulse response: output is a weighted sum of recent inputs
- [[IIR Filter]]: Infinite impulse response: uses past outputs as well as inputs
- [[Biquad]]: A second-order IIR section; higher-order filters are built by cascading biquads
- [[Convolution]]: Sliding one sequence over another and summing products: how an FIR filter works
- [[Filter Group Delay]]: How much a filter delays a signal
- [[Decimation]]: Reducing the sample rate after low-pass filtering

## Frequency domain
- [[Fourier Transform]]: Breaking a signal into its frequency components
- [[FFT]]: Fast Fourier transform: an efficient algorithm to compute a signal's spectrum
- [[Window Function]]: Tapering a block of samples (Hann, Hamming) before an FFT to reduce leakage
- [[Spectrum]]: A plot of a signal's strength at each frequency
- [[CMSIS-DSP]]: ARM's optimised DSP library for Cortex-M: filters, FFTs, matrices, fixed and floating point

## Control
- [[Control System]]: A system that drives an output toward a target
- [[Open-Loop Control]]: Acting without measuring the result
- [[Closed-Loop Control]]: Measuring the output and correcting the input to reduce error
- [[Setpoint]]: The target value a controller is trying to reach
- [[Error Signal]]: Setpoint minus measured value
- [[PID Controller]]: Output = Kp × error + Ki × integral of error + Kd × derivative of error
- [[Proportional Control]]: Output proportional to the error
- [[Integral Action]]: Accumulating error to remove steady-state error
- [[Derivative Action]]: Reacting to the rate of change of error, damping overshoot; sensitive to noise
- [[Integral Windup]]: The integral growing huge while the output is saturated, causing big overshoot
- [[Anti-Windup]]: Stopping or limiting the integral while the output is saturated
- [[PID Tuning]]: Choosing Kp, Ki and Kd, e.g
- [[Control Loop Rate]]: How often the controller runs
- [[Overshoot]]: The output going past the setpoint before settling
- [[Settling Time]]: How long the output takes to stay within a band around the setpoint
- [[Steady-State Error]]: The error left once the system has settled
- [[Bang-Bang Control]]: Fully on or fully off, like a thermostat
- [[Feedforward]]: Adding a predicted output based on the setpoint, so feedback only corrects what's left
- [[Kalman Filter]]: Optimally combining a model with noisy measurements to estimate a state
- [[Sensor Fusion]]: Combining several sensors (e.g
- [[Complementary Filter]]: Blending a fast but drifting sensor with a slow but stable one through high- and low-pass filters

## Maths on MCUs
- [[Lookup Table Interpolation]]: Linear interpolation between table entries for fast function evaluation
- [[CORDIC]]: An algorithm computing sin, cos and atan with only shifts and adds
- [[Integer Square Root]]: Computing a square root with integer operations only
- [[Scaling and Units]]: Choosing units (mV, mA, 0.1 °C) so integer maths keeps enough precision without overflow
- [[Linear Interpolation]]: Estimating a value between two known points
- [[Calibration Curve]]: A mapping (offset and gain, or a table) from raw readings to real units

## Related
- [[Firmware - Map]]
