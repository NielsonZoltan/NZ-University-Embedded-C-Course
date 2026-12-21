---
tags: [concept, gpio, group-inputs]
status: seed
---
# Software SPI

## The idea
SPI implemented by bit-banging GPIOs.

The master needs three outputs (SCK, MOSI, CS) and one input (MISO). For [[SPI Mode|SPI mode 0]]
(CPOL = 0, CPHA = 0: clock idles low, data is sampled on the rising edge), each bit is: put the
bit on MOSI, raise SCK (both sides sample), lower SCK. Most devices send MSB first.

```c
#define SCK_HIGH()  (GPIOA->BSRR = (1u << 5))
#define SCK_LOW()   (GPIOA->BSRR = (1u << (5 + 16)))
#define MOSI_HIGH() (GPIOA->BSRR = (1u << 7))
#define MOSI_LOW()  (GPIOA->BSRR = (1u << (7 + 16)))
#define MISO_READ() ((GPIOA->IDR >> 6) & 1u)

uint8_t soft_spi_xfer(uint8_t out)          // mode 0, MSB first; CS handled by the caller
{
    uint8_t in = 0;
    for (int i = 7; i >= 0; i--) {
        if (out & (1u << i)) { MOSI_HIGH(); } else { MOSI_LOW(); }
        SCK_HIGH();                          // slave samples MOSI on this rising edge
        in = (uint8_t)((in << 1) | MISO_READ());
        SCK_LOW();                           // slave shifts out its next bit
    }
    return in;
}
```

(Pins PA5/PA6/PA7 are just an example; the other modes move the sampling edge or the idle level.)

## Why it matters
- Because SPI has its own clock line, the timing is forgiving: an interrupt that delays one bit just
  makes that clock period longer. That makes SPI one of the easiest protocols to bit-bang.
- Check the slave's datasheet for its minimum clock period and setup/hold times; on a fast MCU the
  loop above may toggle SCK faster than a slow device allows, and you'd add a short delay.
- It's handy for slaves on pins that aren't SPI-capable, or for odd word lengths (9-bit, 12-bit)
  that a hardware peripheral can't do.

## In our designs
- Module 5 uses the hardware SPI peripheral. A software SPI on the same pins is a good way to check
  your understanding of CPOL/CPHA: capture both on a logic analyser and compare.
- If you reuse the hardware SPI's pins for this, set them to GPIO output/input mode instead of their
  alternate function.

## Related
- [[Bit-Banging]]
- [[SPI]]
- [[SPI Mode]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- In mode 0, on which SCK edge does the slave sample MOSI, and what is SCK's idle level?
- Why does an interrupt in the middle of a bit-banged SPI byte usually do no harm?
- What would you change in the code to send LSB first?

## My notes


## Sources
- SPI modes, CPOL/CPHA: RM0394, SPI functional description (clock phase and polarity); slave timing
  from the slave's own datasheet.
- Bit-banging technique: general practice, not checked against a source.
- Module 5: [05_spi_i2c/README.md](../../05_spi_i2c/README.md)
