---
tags: [reference, peripheral, stm32l412, rtc]
status: stub
gen: ee5cc2f973a4
---
# STM32L412 RTC

**Real-time clock** (RTC)

| | |
|---|---|
| Base address | `0x40002800` |
| Group | RTC |
| Interrupts | [[RNG_IRQn]] |
| In C (CMSIS) | `RTC->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[RTC_TR|TR]] | time register | `0x00000000` |
| `+0x004` | [[RTC_DR|DR]] | date register | `0x00002101` |
| `+0x008` | [[RTC_SSR|SSR]] | RTC sub second register | `0x00000000` |
| `+0x00C` | [[RTC_ICSR|ICSR]] | RTC initialization control and status register | `0x00000007` |
| `+0x010` | [[RTC_PRER|PRER]] | prescaler register | `0x007F00FF` |
| `+0x014` | [[RTC_WUTR|WUTR]] | wakeup timer register | `0x0000FFFF` |
| `+0x018` | [[RTC_CR|CR]] | RTC control register | `0x00000000` |
| `+0x024` | [[RTC_WPR|WPR]] | write protection register | `0x00000000` |
| `+0x028` | [[RTC_CALR|CALR]] | RTC calibration register | `0x00000000` |
| `+0x02C` | [[RTC_SHIFTR|SHIFTR]] | shift control register | `0x00000000` |
| `+0x030` | [[RTC_TSTR|TSTR]] | time stamp time register | `0x00000000` |
| `+0x034` | [[RTC_TSDR|TSDR]] | time stamp date register | `0x00000000` |
| `+0x038` | [[RTC_TSSSR|TSSSR]] | timestamp sub second register | `0x00000000` |
| `+0x040` | [[RTC_ALRMAR|ALRMAR]] | RTC alarm A register | `0x00000000` |
| `+0x044` | [[RTC_ALRMASSR|ALRMASSR]] | alarm A sub second register | `0x00000000` |
| `+0x048` | [[RTC_ALRMBR|ALRMBR]] | RTC alarm B register | `0x00000000` |
| `+0x04C` | [[RTC_ALRMBSSR|ALRMBSSR]] | alarm B sub second register | `0x00000000` |
| `+0x050` | [[RTC_SR|SR]] | RTC status register | `0x00000000` |
| `+0x054` | [[RTC_MISR|MISR]] | RTC masked interrupt status register | `0x00000000` |
| `+0x05C` | [[RTC_SCR|SCR]] | RTC status clear register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Real-Time Clock]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
