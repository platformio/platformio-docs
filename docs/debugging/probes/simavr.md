---
description: "Use the simavr debug probe with PlatformIO: configuration, drivers, wiring and supported boards."
---

# simavr

simavr is a lean, mean and hackable AVR simulator. See the [official documentation](https://github.com/buserror/simavr/?utm_source=platformio&utm_medium=docs).

## Configuration {#configuration}

Select this probe with the [`debug_tool`](../../reference/platformio-ini/env/debug-tool.md) option in [`platformio.ini`](../../reference/platformio-ini/index.md):

```ini
[env:myenv]
platform = ...
board = ...
debug_tool = simavr
```

See also:

- [Debugging options](../../reference/platformio-ini/env/debug-options.md)

<!-- begin_platforms -->

## Platforms

| Name | Description |
|---|---|
| [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | Atmel AVR 8-bit MCUs deliver a unique combination of performance, power efficiency and design flexibility. Optimized to speed time to market-and easily adapt to new ones-they are based on the industry's most code-efficient architecture for C and assembly programming |

## Frameworks

| Name | Description |
|---|---|
| [Arduino](../../hardware/frameworks/arduino.mdx) | Arduino Wiring-based Framework allows writing cross-platform software to control devices attached to a wide range of Arduino boards to create all kinds of creative coding, interactive objects, spaces or physical experiences. |

## Boards

| Name | Platform | Debug | MCU | Frequency | Flash | RAM |
|---|---|---|---|---|---|---|
| [ATmega128/A](../../hardware/boards/atmelavr/atmega128.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA128 | 16MHz | 128KB | 4KB |
| [ATmega1280](../../hardware/boards/atmelavr/atmega1280.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1280 | 16MHz | 128KB | 8KB |
| [ATmega1281](../../hardware/boards/atmelavr/atmega1281.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1281 | 16MHz | 128KB | 8KB |
| [ATmega1284](../../hardware/boards/atmelavr/atmega1284.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284 | 16MHz | 128KB | 16KB |
| [ATmega1284P](../../hardware/boards/atmelavr/atmega1284p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 128KB | 16KB |
| [ATmega16](../../hardware/boards/atmelavr/atmega16.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA16 | 16MHz | 16KB | 1KB |
| [ATmega164P/PA](../../hardware/boards/atmelavr/atmega164p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA164P | 16MHz | 16KB | 1KB |
| [ATmega168/A](../../hardware/boards/atmelavr/atmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 16KB | 1KB |
| [ATmega168P/PA](../../hardware/boards/atmelavr/atmega168p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168P | 16MHz | 16KB | 1KB |
| [ATmega2560](../../hardware/boards/atmelavr/atmega2560.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 256KB | 8KB |
| [ATmega324A](../../hardware/boards/atmelavr/atmega324a.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA324A | 16MHz | 32KB | 2KB |
| [ATmega324P](../../hardware/boards/atmelavr/atmega324p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA324P | 16MHz | 32KB | 2KB |
| [ATmega324PA](../../hardware/boards/atmelavr/atmega324pa.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA324PA | 16MHz | 32KB | 2KB |
| [ATmega328](../../hardware/boards/atmelavr/atmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328 | 16MHz | 32KB | 2KB |
| [ATmega328P/PA](../../hardware/boards/atmelavr/atmega328p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 32KB | 2KB |
| [ATmega48/A](../../hardware/boards/atmelavr/atmega48.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA48 | 16MHz | 4KB | 512B |
| [ATmega48P/PA](../../hardware/boards/atmelavr/atmega48p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA48P | 16MHz | 4KB | 512B |
| [ATmega644P/PA](../../hardware/boards/atmelavr/atmega644p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644P | 16MHz | 64KB | 4KB |
| [ATmega8/A](../../hardware/boards/atmelavr/atmega8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA8 | 16MHz | 8KB | 1KB |
| [ATmega88/A](../../hardware/boards/atmelavr/atmega88.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA88 | 16MHz | 8KB | 1KB |
| [ATmega88P/PA](../../hardware/boards/atmelavr/atmega88p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA88P | 16MHz | 8KB | 1KB |
| [ATtiny13](../../hardware/boards/atmelavr/attiny13.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY13 | 9MHz | 1KB | 64B |
| [ATtiny13A](../../hardware/boards/atmelavr/attiny13a.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY13A | 9MHz | 1KB | 64B |
| [Adafruit Bluefruit Micro](../../hardware/boards/atmelavr/bluefruitmicro.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Adafruit Circuit Playground Classic](../../hardware/boards/atmelavr/circuitplay-classic.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Adafruit Feather 328P](../../hardware/boards/atmelavr/feather328p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [Adafruit Feather 32u4](../../hardware/boards/atmelavr/feather32u4.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Adafruit Flora](../../hardware/boards/atmelavr/flora8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Adafruit Gemma](../../hardware/boards/atmelavr/gemma.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY85 | 8MHz | 8KB | 512B |
| [Adafruit ItsyBitsy 3V/8MHz](../../hardware/boards/atmelavr/itsybitsy32u4-3v.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Adafruit ItsyBitsy 5V/16MHz](../../hardware/boards/atmelavr/itsybitsy32u4-5v.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Adafruit Metro](../../hardware/boards/atmelavr/metro.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Adafruit Pro Trinket 3V/12MHz (FTDI)](../../hardware/boards/atmelavr/protrinket3ftdi.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 12MHz | 28KB | 2KB |
| [Adafruit Pro Trinket 3V/12MHz (USB)](../../hardware/boards/atmelavr/protrinket3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 12MHz | 28KB | 2KB |
| [Adafruit Pro Trinket 5V/16MHz (FTDI)](../../hardware/boards/atmelavr/protrinket5ftdi.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 28KB | 2KB |
| [Adafruit Pro Trinket 5V/16MHz (USB)](../../hardware/boards/atmelavr/protrinket5.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 28KB | 2KB |
| [Adafruit Trinket 3V/8MHz](../../hardware/boards/atmelavr/trinket3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY85 | 8MHz | 8KB | 512B |
| [Adafruit Trinket 5V/16MHz](../../hardware/boards/atmelavr/trinket5.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY85 | 16MHz | 8KB | 512B |
| [Alorium Hinj](../../hardware/boards/atmelavr/alorium-hinj.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Alorium Sno](../../hardware/boards/atmelavr/alorium-sno.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Alorium XLR8](../../hardware/boards/atmelavr/alorium-xlr8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Anarduino MiniWireless](../../hardware/boards/atmelavr/miniwireless.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Arduboy](../../hardware/boards/atmelavr/arduboy.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduboy DevKit](../../hardware/boards/atmelavr/arduboy-devkit.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino BT ATmega168](../../hardware/boards/atmelavr/btatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino BT ATmega328](../../hardware/boards/atmelavr/btatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 28KB | 2KB |
| [Arduino Duemilanove or Diecimila ATmega168](../../hardware/boards/atmelavr/diecimilaatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino Duemilanove or Diecimila ATmega328](../../hardware/boards/atmelavr/diecimilaatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Arduino Esplora](../../hardware/boards/atmelavr/esplora.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Ethernet](../../hardware/boards/atmelavr/ethernet.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Arduino Fio](../../hardware/boards/atmelavr/fio.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [Arduino Industrial 101](../../hardware/boards/atmelavr/chiwawa.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Leonardo](../../hardware/boards/atmelavr/leonardo.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Leonardo ETH](../../hardware/boards/atmelavr/leonardoeth.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino LilyPad ATmega168](../../hardware/boards/atmelavr/lilypadatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 8MHz | 14KB | 1KB |
| [Arduino LilyPad ATmega328](../../hardware/boards/atmelavr/lilypadatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [Arduino LilyPad USB](../../hardware/boards/atmelavr/lilypadusb.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Arduino Mega ADK](../../hardware/boards/atmelavr/megaadk.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [Arduino Mega or Mega 2560 ATmega1280](../../hardware/boards/atmelavr/megaatmega1280.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1280 | 16MHz | 124KB | 8KB |
| [Arduino Mega or Mega 2560 ATmega2560 (Mega 2560)](../../hardware/boards/atmelavr/megaatmega2560.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [Arduino Micro](../../hardware/boards/atmelavr/micro.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Mini ATmega168](../../hardware/boards/atmelavr/miniatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino Mini ATmega328](../../hardware/boards/atmelavr/miniatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 28KB | 2KB |
| [Arduino NG or older ATmega168](../../hardware/boards/atmelavr/atmegangatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino NG or older ATmega8](../../hardware/boards/atmelavr/atmegangatmega8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA8 | 16MHz | 7KB | 1KB |
| [Arduino Nano ATmega168](../../hardware/boards/atmelavr/nanoatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino Nano ATmega328](../../hardware/boards/atmelavr/nanoatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Arduino Nano ATmega328 (New Bootloader)](../../hardware/boards/atmelavr/nanoatmega328new.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Arduino Pro or Pro Mini ATmega168 (3.3V, 8 MHz)](../../hardware/boards/atmelavr/pro8mhzatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 8MHz | 14KB | 1KB |
| [Arduino Pro or Pro Mini ATmega168 (5V, 16 MHz)](../../hardware/boards/atmelavr/pro16mhzatmega168.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168 | 16MHz | 14KB | 1KB |
| [Arduino Pro or Pro Mini ATmega328 (3.3V, 8 MHz)](../../hardware/boards/atmelavr/pro8mhzatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [Arduino Pro or Pro Mini ATmega328 (5V, 16 MHz)](../../hardware/boards/atmelavr/pro16mhzatmega328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Arduino Robot Control](../../hardware/boards/atmelavr/robotcontrol.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Robot Motor](../../hardware/boards/atmelavr/robotmotor.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Uno](../../hardware/boards/atmelavr/uno.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Arduino Uno Mini](../../hardware/boards/atmelavr/uno-mini.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Arduino Yun](../../hardware/boards/atmelavr/yun.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Arduino Yun Mini](../../hardware/boards/atmelavr/yunmini.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [BQ ZUM BT-328](../../hardware/boards/atmelavr/zumbt328.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 28KB | 2KB |
| [BitWizard Raspduino](../../hardware/boards/atmelavr/raspduino.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Controllino Maxi](../../hardware/boards/atmelavr/controllino-maxi.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [Controllino Maxi Automation](../../hardware/boards/atmelavr/controllino-maxi-automation.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [Controllino Mega](../../hardware/boards/atmelavr/controllino-mega.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [Controllino Mini](../../hardware/boards/atmelavr/controllino-mini.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Digispark USB](../../hardware/boards/atmelavr/digispark-tiny.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY85 | 16MHz | 5.87KB | 512B |
| [Engduino 3](../../hardware/boards/atmelavr/engduinov3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [EnviroDIY Mayfly](../../hardware/boards/atmelavr/mayfly.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [FYSETC F6 V1.3](../../hardware/boards/atmelavr/fysetc-f6-13.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 252KB | 8KB |
| [Generic ATtiny2313](../../hardware/boards/atmelavr/attiny2313.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY2313 | 8MHz | 2KB | 128B |
| [Generic ATtiny24](../../hardware/boards/atmelavr/attiny24.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY24 | 8MHz | 2KB | 128B |
| [Generic ATtiny25](../../hardware/boards/atmelavr/attiny25.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY25 | 8MHz | 2KB | 128B |
| [Generic ATtiny4313](../../hardware/boards/atmelavr/attiny4313.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY4313 | 8MHz | 4KB | 256B |
| [Generic ATtiny44](../../hardware/boards/atmelavr/attiny44.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY44 | 8MHz | 4KB | 256B |
| [Generic ATtiny45](../../hardware/boards/atmelavr/attiny45.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY45 | 8MHz | 4KB | 256B |
| [Generic ATtiny84](../../hardware/boards/atmelavr/attiny84.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY84 | 8MHz | 8KB | 512B |
| [Generic ATtiny85](../../hardware/boards/atmelavr/attiny85.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATTINY85 | 8MHz | 8KB | 512B |
| [LightBlue Bean](../../hardware/boards/atmelavr/lightblue-bean.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [LightBlue Bean+](../../hardware/boards/atmelavr/lightblue-beanplus.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [LightUp](../../hardware/boards/atmelavr/lightup.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [Linino One](../../hardware/boards/atmelavr/one.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [LinkIt Smart 7688 Duo](../../hardware/boards/atmelavr/smart7688.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [LoRa32u4II (868-915MHz)](../../hardware/boards/atmelavr/lora32u4ii.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [LowPowerLab MightyHat](../../hardware/boards/atmelavr/mightyhat.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31KB | 2KB |
| [LowPowerLab Moteino](../../hardware/boards/atmelavr/moteino.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [LowPowerLab Moteino (8Mhz)](../../hardware/boards/atmelavr/moteino8mhz.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [LowPowerLab MoteinoMEGA](../../hardware/boards/atmelavr/moteinomega.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 127KB | 16KB |
| [Microduino Core (Atmega168PA@16M,5V)](../../hardware/boards/atmelavr/168pa16m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168P | 16MHz | 15.50KB | 1KB |
| [Microduino Core (Atmega168PA@8M,3.3V)](../../hardware/boards/atmelavr/168pa8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA168P | 8MHz | 15.50KB | 1KB |
| [Microduino Core (Atmega328P@16M,5V)](../../hardware/boards/atmelavr/328p16m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [Microduino Core (Atmega328P@8M,3.3V)](../../hardware/boards/atmelavr/328p8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [Microduino Core USB (ATmega32U4@16M,5V)](../../hardware/boards/atmelavr/32u416m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Microduino Core+ (ATmega1284P@16M,5V)](../../hardware/boards/atmelavr/1284p16m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 127KB | 16KB |
| [Microduino Core+ (ATmega1284P@8M,3.3V)](../../hardware/boards/atmelavr/1284p8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [Microduino Core+ (Atmega644PA@16M,5V)](../../hardware/boards/atmelavr/644pa16m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644P | 16MHz | 63KB | 4KB |
| [Microduino Core+ (Atmega644PA@8M,3.3V)](../../hardware/boards/atmelavr/644pa8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644P | 8MHz | 63KB | 4KB |
| [OpenEnergyMonitor emonPi](../../hardware/boards/atmelavr/emonpi.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 30KB | 2KB |
| [Original Prusa i3 MK3 Multi Material 2.0 Upgrade](../../hardware/boards/atmelavr/prusa-mm-control.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [PanStamp AVR](../../hardware/boards/atmelavr/panstampavr.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [Pololu A-Star 32U4](../../hardware/boards/atmelavr/a-star32u4.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [Prusa RAMBo](../../hardware/boards/atmelavr/prusa-rambo.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 252KB | 8KB |
| [Quirkbot](../../hardware/boards/atmelavr/quirkbot.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [RedBearLab Blend](../../hardware/boards/atmelavr/blend.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [RedBearLab Blend Micro 3.3V/16MHz (overclock)](../../hardware/boards/atmelavr/blendmicro16.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [RedBearLab Blend Micro 3.3V/8MHz](../../hardware/boards/atmelavr/blendmicro8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [RepRap RAMBo](../../hardware/boards/atmelavr/reprap-rambo.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 252KB | 8KB |
| [SODAQ GaLoRa](../../hardware/boards/atmelavr/sodaq-galora.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [SODAQ Mbili](../../hardware/boards/atmelavr/sodaq-mbili.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [SODAQ Moja](../../hardware/boards/atmelavr/sodaq-moja.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [SODAQ Ndogo](../../hardware/boards/atmelavr/sodaq-ndogo.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [SODAQ Tatu](../../hardware/boards/atmelavr/sodaq-tatu.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [Sanguino ATmega1284p (16MHz)](../../hardware/boards/atmelavr/sanguino-atmega1284p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 127KB | 16KB |
| [Sanguino ATmega1284p (8MHz)](../../hardware/boards/atmelavr/sanguino-atmega1284-8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 8MHz | 127KB | 16KB |
| [Sanguino ATmega644 or ATmega644A (16 MHz)](../../hardware/boards/atmelavr/sanguino-atmega644.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644 | 16MHz | 63KB | 4KB |
| [Sanguino ATmega644 or ATmega644A (8 MHz)](../../hardware/boards/atmelavr/sanguino-atmega644-8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644 | 8MHz | 63KB | 4KB |
| [Sanguino ATmega644P or ATmega644PA (16 MHz)](../../hardware/boards/atmelavr/sanguino-atmega644p.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644P | 16MHz | 63KB | 4KB |
| [Sanguino ATmega644P or ATmega644PA (8 MHz)](../../hardware/boards/atmelavr/sanguino-atmega644p-8m.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA644P | 8MHz | 63KB | 4KB |
| [Seeeduino](../../hardware/boards/atmelavr/seeeduino.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [SparkFun ATmega128RFA1 Dev Board](../../hardware/boards/atmelavr/sparkfun-satmega128rfa1.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA128RFA1 | 16MHz | 124KB | 16KB |
| [SparkFun Digital Sandbox](../../hardware/boards/atmelavr/sparkfun-digitalsandbox.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [SparkFun Fio V3 3.3V/8MHz](../../hardware/boards/atmelavr/sparkfun-fiov3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [SparkFun Makey Makey](../../hardware/boards/atmelavr/sparkfun-makeymakey.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [SparkFun Mega Pro 3.3V/8MHz](../../hardware/boards/atmelavr/sparkfun-megapro8mhz.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 8MHz | 252KB | 8KB |
| [SparkFun Mega Pro 5V/16MHz](../../hardware/boards/atmelavr/sparkfun-megapro16mhz.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 16MHz | 248KB | 8KB |
| [SparkFun Mega Pro Mini 3.3V](../../hardware/boards/atmelavr/sparkfun-megamini.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA2560 | 8MHz | 252KB | 8KB |
| [SparkFun MicroView](../../hardware/boards/atmelavr/uview.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [SparkFun Pro Micro 3.3V/8MHz](../../hardware/boards/atmelavr/sparkfun-promicro8.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [SparkFun Pro Micro 5V/16MHz](../../hardware/boards/atmelavr/sparkfun-promicro16.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [SparkFun Qduino Mini](../../hardware/boards/atmelavr/sparkfun-qduinomini.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 8MHz | 28KB | 2.50KB |
| [SparkFun RedBoard](../../hardware/boards/atmelavr/sparkfun-redboard.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [SparkFun Serial 7-Segment Display](../../hardware/boards/atmelavr/sparkfun-serial7seg.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 31.50KB | 2KB |
| [SpellFoundry Sleepy Pi 2](../../hardware/boards/atmelavr/sleepypi.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [Talk2 Whisper Node](../../hardware/boards/atmelavr/whispernode.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
| [The Things Uno](../../hardware/boards/atmelavr/the-things-uno.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [TinyCircuits TinyDuino Processor Board](../../hardware/boards/atmelavr/tinyduino.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [TinyCircuits TinyLily Mini Processor](../../hardware/boards/atmelavr/tinylily.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 8MHz | 30KB | 2KB |
| [USBasp stick](../../hardware/boards/atmelavr/usbasp.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA8 | 12MHz | 8KB | 1KB |
| [Wicked Device WildFire V2](../../hardware/boards/atmelavr/wildfirev2.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 120.00KB | 16KB |
| [Wicked Device WildFire V3](../../hardware/boards/atmelavr/wildfirev3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 16MHz | 127KB | 16KB |
| [ftDuino](../../hardware/boards/atmelavr/ftduino.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA32U4 | 16MHz | 28KB | 2.50KB |
| [nicai-systems BOB3 coding bot](../../hardware/boards/atmelavr/bob3.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA88 | 8MHz | 8KB | 1KB |
| [nicai-systems NIBO 2 robot](../../hardware/boards/atmelavr/nibo2.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA128 | 16MHz | 128KB | 4KB |
| [nicai-systems NIBO burger robot](../../hardware/boards/atmelavr/niboburger.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA16 | 15MHz | 16KB | 1KB |
| [nicai-systems NIBO burger robot with Tuning Kit](../../hardware/boards/atmelavr/niboburger-1284.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 20MHz | 128KB | 16KB |
| [nicai-systems NIBObee robot](../../hardware/boards/atmelavr/nibobee.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA16 | 15MHz | 16KB | 1KB |
| [nicai-systems NIBObee robot with Tuning Kit](../../hardware/boards/atmelavr/nibobee-1284.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA1284P | 20MHz | 128KB | 16KB |
| [ubIQio Ardhat](../../hardware/boards/atmelavr/ardhat.md) | [Atmel AVR](../../hardware/platforms/atmelavr.mdx) | External | ATMEGA328P | 16MHz | 31.50KB | 2KB |
