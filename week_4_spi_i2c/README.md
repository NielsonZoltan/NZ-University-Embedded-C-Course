# Week 4: SPI, I2C, and Peripheral Communication

Welcome to Week 4 of the NZ Embedded C Course. This week covers two key serial communication protocols: SPI and I2C. You'll learn how to send and receive data using STM32 HAL APIs, explore timing diagrams, and connect to external devices.

---

## ✅ Topics Covered

- SPI master communication (polling and interrupt)
- I2C master communication (read/write)
- Peripheral configuration via STM32CubeMX
- Interfacing with external devices (e.g., sensors, EEPROM, or loopback testing)
- Debugging bus traffic with logic analyzers or UART logs

---

## 🛠️ Tasks

### Task 1: SPI Loopback or External Echo
- Configure SPI1 as Full-Duplex Master
- Connect MISO to MOSI for loopback (or use second STM32)
- Send byte and verify response
- Use `HAL_SPI_TransmitReceive()`

### Task 2: I2C Scan and Communicate
- Configure I2C1
- Scan address range 0x08–0x77
- Print responsive addresses
- Write/read from EEPROM (or simulate)

### Task 3: Compare Blocking vs Interrupt APIs
- Convert SPI loopback to use `HAL_SPI_TransmitReceive_IT()`
- Add UART print when callback finishes
- Compare responsiveness

---

## 🔍 Concepts

- SPI: full-duplex, clock polarity/phase
- I2C: start/stop, ACK/NACK, address byte
- Pull-ups for I2C lines
- Callback-based architecture vs polling

---

<!-- ## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week4
git add .
git commit -m "Week 4: SPI and I2C communication"
git push
```

---

## 🧪 Directory Structure

```plaintext
week4_spi_i2c/
├── README.md
└── examples/
    ├── spi_loopback.c
    ├── i2c_scanner.c
    └── spi_interrupt.c
``` -->

> These starter examples will help you understand data transfer and protocol-level behavior. Use them with physical wiring or loopback headers.
