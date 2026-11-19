---
tags: [index, reliability]
status: index
gen: 1711b4f56e6c
---
# Reliability Safety and Security - Index

Firmware that keeps working, fails safely, and can't easily be tampered with.

## Reliability
- [[Reliability]]: The probability a system works without failure over time
- [[MTBF]]: Mean time between failures
- [[Fault]]: A defect or abnormal condition (a bit flip, a bad sensor)
- [[Failure]]: The system not doing what it should, as a result of a fault
- [[Fault Tolerance]]: Continuing to work correctly despite faults
- [[Redundancy]]: Duplicating parts or data so one failure isn't fatal
- [[Single Event Upset]]: A bit flipped in memory by radiation
- [[ECC Memory]]: Memory with error-correcting codes that fix single-bit errors
- [[Watchdog Reset Recovery]]: Detecting at startup that a watchdog reset happened, and logging or entering a safe mode
- [[Task Health Monitoring]]: Each task checking in; the watchdog is fed only when all have
- [[Safe State Design]]: Defining what the outputs do on power-up, reset and fault
- [[Power-Fail Handling]]: Detecting a supply drop (PVD) and saving critical data in time
- [[Programmable Voltage Detector]]: An STM32 feature raising an interrupt when the supply drops below a set level
- [[Data Integrity]]: Making sure stored or sent data isn't corrupted, with CRCs and redundant copies
- [[Atomic Settings Update]]: Writing new settings to a second location and switching over only when it's complete and verified

## Safety standards
- [[Functional Safety]]: Making sure a system doesn't cause harm when it fails
- [[IEC 61508]]: The general functional-safety standard for electrical and programmable systems
- [[ISO 26262]]: The automotive functional-safety standard
- [[IEC 60730]]: Safety standard for automatic controls in home appliances (Class B software tests)
- [[SIL]]: Safety integrity level (1-4) from IEC 61508
- [[ASIL]]: Automotive safety integrity level (A-D) from ISO 26262
- [[Self-Test]]: Firmware checking its own CPU, RAM, flash and clock at startup or periodically
- [[Flash CRC Check]]: Computing a CRC over the firmware image and comparing it with a stored value

## Security
- [[Firmware Security]]: Protecting firmware from being read, modified or replaced
- [[Secure Boot]]: Each boot stage checking the next stage's signature before running it
- [[Bootloader]]: A small program that runs first and can update the main application
- [[Firmware Update]]: Replacing the application in the field, ideally with a fallback if it fails
- [[A B Partitioning]]: Two application slots, so an update goes to the inactive one and the old one remains as a fallback
- [[Digital Signature]]: Proof that data came from the holder of a private key and hasn't changed
- [[Public-Key Cryptography]]: Encryption and signing using a public/private key pair (RSA, ECC)
- [[Symmetric Encryption]]: Encryption with one shared key (AES)
- [[Hash (cryptographic)]]: A one-way fingerprint of data (SHA-256) where finding collisions is infeasible
- [[Attack Surface]]: Every way an attacker could interact with the device: debug port, UART, radio, updates
- [[Debug Port Lockdown]]: Disabling or protecting SWD/JTAG in production (RDP level 1 or 2)
- [[Side-Channel Attack]]: Extracting secrets from power use, timing or electromagnetic emissions
- [[Fault Injection Attack]]: Glitching the supply or clock to make the chip skip security checks
- [[Input Validation]]: Checking all external input before trusting it
- [[Least Privilege]]: Giving each part only the access it needs
- [[Security]]: Protecting a system against deliberate attack
- [[Serial Number]]: A unique per-device identifier, often from the unique device ID

## Related
- [[Firmware - Map]]
