# Week 5: ADC, DAC, and Analog Circuits

Welcome to Week 5 of the NZ Embedded C Course. This week introduces analog interfacing using the ADC and DAC peripherals. You'll wire up voltage dividers and generate waveforms to better understand real-world analog input/output.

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

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week5
git add .
git commit -m "Week 5: ADC/DAC analog circuit tasks"
git push
```

---

## 🧪 Directory Structure

```plaintext
week5_adc_dac/
├── README.md
└── examples/
    ├── adc_polling_uart.c
    ├── adc_interrupt_filter.c
    └── dac_ramp_waveform.c
```

> These starter examples demonstrate analog input/output and signal smoothing. Combine them with real analog circuits like potentiometers or voltage dividers.
