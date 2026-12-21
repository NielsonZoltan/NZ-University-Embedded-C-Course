# Module 6: ADC, DAC, and Analog Circuits

Welcome to Module 6 of the NZ Embedded C Course. This module introduces analog interfacing using the ADC and DAC peripherals. You'll wire up voltage dividers and generate waveforms to better understand real-world analog input/output.

---

## ✅ Topics Covered

- STM32 ADC basics (single-channel, polling and interrupt)
- DAC output for waveform generation (if available)
- Voltage divider circuit design
- Analog signal sampling and software filtering
- HAL vs LL ADC/DAC configuration
- Terminal-based data logging and debugging

---

## 🛠️ Tasks

### Task 1: Sample Analog Voltage on ADC
- Configure ADC channel (e.g., `PA0`)
- Read value with `HAL_ADC_PollForConversion()`
- Convert result to voltage (0–3.3V scale)
- Print to UART

### Task 2: Use ADC with Interrupt and Filter
- Set up ADC in interrupt mode
- On each conversion complete, average last N samples
- Print filtered result over UART

### Task 3: Output DAC Waveform (Optional if DAC is supported)
- Configure DAC output (e.g., `PA4`)
- Output triangle or ramp waveform with `HAL_DAC_SetValue()`
- Delay to control slope

---

## 🔍 Concepts

- ADC resolution (e.g., 12-bit → 0–4095)
- Voltage reference and scaling
- Noise and filtering
- Nyquist sampling basics
- Simple moving average (SMA) filter

---

## 🏁 Done when

You're finished with this module when you can do these without AI (looking up exact names and values is fine), not when you've spent a set amount of time on it.

- [ ] Convert a raw 12-bit reading to millivolts with integer maths, without overflow (widen before you multiply)
- [ ] Explain what a moving average does to noise, and what it costs in response time
- [ ] Pick a sample rate for a signal and explain it with Nyquist

---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/06_adc_dac
git add .
git commit -m "Module 6: ADC/DAC analog circuit tasks"
git push
```

---

## 🧪 Directory Structure

```plaintext
06_adc_dac/
├── README.md
└── examples/
    ├── adc_polling_uart.c
    ├── adc_interrupt_filter.c
    └── dac_ramp_waveform.c
```

> These starter examples demonstrate analog input/output and signal smoothing. Combine them with real analog circuits like potentiometers or voltage dividers.
