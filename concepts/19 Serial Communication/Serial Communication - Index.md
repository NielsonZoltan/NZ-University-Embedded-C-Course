---
tags: [index, comms]
status: index
gen: 2ed8e44e6ba0
---
# Serial Communication - Index

Talking to PCs, sensors and other chips. Modules 3 and 5 of the course.

## Fundamentals
- [[Serial vs Parallel]]: Serial sends one bit at a time on one line; parallel sends several bits at once on several lines
- [[Synchronous Serial]]: Serial with a shared clock line (SPI, I2C)
- [[Asynchronous Serial]]: Serial without a clock line: both ends agree on the bit rate (UART)
- [[Full Duplex]]: Sending and receiving at the same time
- [[Half Duplex]]: Sending or receiving, one direction at a time
- [[Simplex]]: Data in one direction only
- [[Protocol]]: The agreed rules for exchanging data: framing, timing, meaning
- [[Bus Topology]]: How devices connect: point-to-point, multi-drop bus, daisy chain
- [[Controller and Peripheral]]: The device that starts transfers (controller) and the one that responds (peripheral/target)
- [[Physical Layer]]: The electrical side of a link: voltages, wiring, connectors
- [[Line Coding]]: How bits are represented on the wire, e.g
- [[Manchester Encoding]]: Each bit is a transition (low-high or high-low), so the clock can be recovered from the data

## UART
- [[UART]]: Universal asynchronous receiver-transmitter: serial with TX and RX lines, no clock
- [[USART]]: A UART that can also run synchronously with a clock
- [[LPUART]]: Low-power UART that can run from the LSE and wake the chip from Stop mode
- [[Baud Rate]]: Symbols per second; for UART, bits per second (9600, 115200)
- [[Baud Rate Error]]: The mismatch between the two ends' bit rates
- [[UART Frame]]: Idle high; a start bit (low), 5-9 data bits LSB first, optional parity, 1-2 stop bits (high)
- [[8N1]]: The common frame format: 8 data bits, no parity, 1 stop bit
- [[Parity Bit]]: An extra bit making the count of 1s even or odd, to detect single-bit errors
- [[Framing Error]]: A stop bit read as 0: wrong baud rate or noise
- [[Overrun Error]]: A new byte arriving before the last one was read
- [[Noise Error]]: The UART's oversampling saw disagreeing samples within a bit
- [[Break Condition]]: Holding the line low for longer than a frame, used as a special signal
- [[UART Idle Line Detection]]: An interrupt when the line goes idle after data, marking the end of a variable-length message
- [[UART Receive with DMA]]: DMA fills a circular buffer and the idle-line interrupt says a message ended: the robust way to receive
- [[Hardware Flow Control]]: RTS and CTS lines that tell the other side to pause sending
- [[Software Flow Control]]: XON and XOFF characters in the data stream that pause and resume sending
- [[Virtual COM Port]]: A USB device that looks like a serial port on the PC
- [[TX RX Crossover]]: Connect TX to RX and RX to TX, plus ground
- [[Serial Terminal]]: A PC program showing serial data (PuTTY, Tera Term, the CubeIDE console)
- [[RS-232]]: An old serial standard using ±3 to ±15 V, inverted
- [[RS-485]]: Differential, multi-drop serial for long, noisy industrial links (up to 1200 m)
- [[Transceiver]]: A chip converting logic-level signals to a physical layer like RS-485 or CAN

## SPI
- [[SPI]]: Synchronous, full-duplex bus: SCK, MOSI, MISO and a chip select per device
- [[SPI Mode]]: CPOL (idle clock level) and CPHA (sampling edge) give modes 0-3; mode 0 is most common
- [[SPI Signals]]: SCK clock, MOSI (controller out), MISO (controller in), CS/NSS chip select
- [[Chip Select]]: Active-low line selecting which SPI device is listening
- [[SPI Daisy Chain]]: Several SPI devices connected output to input, sharing one chip select
- [[Quad-SPI]]: SPI using 4 data lines, mostly for external flash; supports memory-mapped mode
- [[SPI Full-Duplex Transfer]]: Every byte sent clocks a byte in; to read, you send dummy bytes

## I2C
- [[I2C]]: Two-wire bus (SDA, SCL), open-drain with pull-ups, 7-bit addresses, many devices
- [[I2C Address]]: A 7-bit device address; the address byte is (addr shifted left 1) plus the R/W bit
- [[I2C Speed]]: Standard 100 kHz, Fast 400 kHz, Fast-mode Plus 1 MHz
- [[I2C Start and Stop]]: START: SDA falls while SCL is high
- [[Repeated Start]]: A START without a STOP first, to switch from writing a register address to reading
- [[ACK and NACK]]: After each byte the receiver pulls SDA low (ACK); leaving it high (NACK) means no device or end of read
- [[Clock Stretching]]: A peripheral holding SCL low to make the controller wait
- [[I2C Pull-Up Sizing]]: Typical 4.7 kΩ; smaller for faster speeds or longer, more capacitive buses
- [[I2C Bus Recovery]]: Toggling SCL to free a device stuck holding SDA low after a reset
- [[I2C Scanner]]: Code that tries every address and reports which ones ACK
- [[Register-Based Device]]: Most sensors: write a register address, then read or write data at it
- [[SMBus]]: System Management Bus: an I2C variant with timeouts and stricter levels, used in batteries and PCs

## Other buses
- [[CAN Bus]]: Controller Area Network: a robust differential multi-drop bus with message IDs and arbitration, used in vehicles and industry
- [[CAN Frame]]: An ID (11 or 29 bits), up to 8 data bytes (64 in CAN FD) and a CRC
- [[Arbitration]]: Resolving which device gets the bus when several start at once; in CAN, the lowest ID wins without data loss
- [[CAN FD]]: CAN with flexible data rate: faster data phase and up to 64 bytes
- [[LIN]]: Local Interconnect Network: a cheap single-wire automotive bus built on UART
- [[USB]]: Universal Serial Bus: a host-controlled bus with device classes
- [[USB Device]]: The peripheral side of USB; the STM32 acts as a device to a PC host
- [[USB Class]]: Standard device types the host has drivers for: CDC (serial), HID (keyboard), MSC (storage)
- [[USB CDC]]: The communications device class: makes the device appear as a serial port
- [[USB HID]]: Human interface device class: keyboards, mice, custom reports, no driver needed
- [[USB Enumeration]]: The host asking a new device for its descriptors and assigning it an address
- [[USB Descriptor]]: Data a device returns describing itself: device, configuration, interface, endpoint, strings
- [[USB Endpoint]]: A buffer for one direction of data flow on a USB device
- [[I2S]]: A serial bus for audio data: bit clock, word select and data
- [[1-Wire]]: A single-wire bus (plus ground) from Maxim, used by temperature sensors like the DS18B20
- [[IrDA]]: Infrared serial communication; STM32 USARTs include an IrDA mode
- [[Smartcard Interface]]: ISO 7816 mode of STM32 USARTs for talking to smart cards
- [[Ethernet]]: Wired networking
- [[TCP IP]]: The internet protocol stack; on MCUs usually lwIP
- [[Bluetooth Low Energy]]: A low-power wireless protocol for short-range links to phones
- [[Wireless Module]]: A pre-certified radio module (Wi-Fi, BLE, LoRa) driven over UART or SPI
- [[AT Commands]]: Text commands (starting with AT) used to control modems and wireless modules over UART

## Protocol design
- [[Framing]]: Marking where messages start and end in a byte stream
- [[Start Byte and Length]]: A simple frame: a start marker, a length, the data and a checksum
- [[COBS]]: Consistent overhead byte stuffing: removes all zero bytes so 0 can mark the end of a frame
- [[SLIP]]: A simple framing that ends frames with a special byte and escapes it inside the data
- [[Checksum]]: A simple sum of the data bytes to detect corruption
- [[CRC]]: A strong error-detecting code computed by polynomial division; CRC-16 and CRC-32 are common
- [[Internet Checksum]]: The ones'-complement 16-bit sum used by IP, TCP and UDP
- [[Command Protocol]]: A set of commands and responses over a link, e.g
- [[Command Line Interface]]: A text console over UART for typing commands to the firmware
- [[Modbus]]: A simple request/response industrial protocol over RS-485 (RTU) or TCP
- [[Timeout]]: Giving up on an expected response after a set time, so a missing device doesn't hang the firmware
- [[Message Acknowledgement]]: The receiver confirming a message arrived, so the sender can retry if not

## Error detection theory
- [[Coding Theory]]: The study of adding redundant bits to data so errors can be detected or corrected
- [[Error Detection vs Correction]]: Detection only says the data is bad (CRC, parity); correction also says which bits to fix (Hamming code, ECC)
- [[Bit Error]]: A single bit flipped in transit or storage, e.g
- [[Burst Error]]: Several bits close together corrupted at once
- [[Codeword]]: A valid message plus its check bits: what the receiver expects to see if nothing went wrong
- [[Hamming Distance]]: The number of bit positions in which two values differ
- [[Linear Code]]: A code where XORing two codewords always gives another codeword
- [[GF(2)]]: Arithmetic on just 0 and 1 where addition is XOR and multiplication is AND
- [[Polynomial over GF(2)]]: Treating a bit string as polynomial coefficients: 1101 is x^3 + x^2 + 1
- [[Mod-2 Long Division]]: Long division of bit strings using XOR instead of subtraction
- [[Generator Polynomial]]: The fixed divisor a CRC uses
- [[CRC Parameters]]: The settings that pin down a CRC variant: width, poly, init, refin, refout, xorout, and the check value
- [[Reflected CRC]]: A CRC that processes each byte LSB first, matching how UARTs and Ethernet send bits
- [[CRC Check Value]]: The CRC of the ASCII string "123456789": the standard test that an implementation matches a spec
- [[CRC Residue]]: The constant left over when a CRC is run across data plus its own correct CRC; lets a receiver check a frame in one pass
- [[CRC-32]]: The 32-bit CRC used by Ethernet, zip and PNG: poly 0x04C11DB7, reflected, init and xorout 0xFFFFFFFF
- [[Frame Check Sequence]]: The check value (usually a CRC) carried at the end of a frame, as in Ethernet
- [[Bitwise CRC]]: Computing a CRC one bit at a time with shifts and XORs: small and slow
- [[Table-Driven CRC]]: Computing a CRC a byte at a time using a 256-entry lookup table: fast, at the cost of 1 KB of flash for CRC-32
- [[Linear Feedback Shift Register]]: A shift register whose input is an XOR of some of its outputs
- [[Hamming Code]]: A code that adds a few parity bits so a single bit error can be located and corrected
- [[Forward Error Correction]]: Sending enough redundancy that the receiver can fix errors without asking for a resend

## Related
- [[Firmware - Map]]
