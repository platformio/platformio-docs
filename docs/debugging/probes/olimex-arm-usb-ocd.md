---
description: "Use the Olimex ARM-USB-OCD debug probe with PlatformIO: configuration, drivers, wiring and supported boards."
---

# Olimex ARM-USB-OCD

[![](./img/olimex-arm-usb-ocd.jpg)](https://www.olimex.com/Products/ARM/JTAG/ARM-USB-OCD/?utm_source=platformio&utm_medium=docs)

3-IN-1 fast USB ARM/ESP32 JTAG, USB-to-RS232 virtual port and power supply 5-9-12VDC device (supported by OpenOCD ARM debugger software). See the [official documentation](https://www.olimex.com/Products/ARM/JTAG/ARM-USB-OCD/?utm_source=platformio&utm_medium=docs).

## Configuration {#configuration}

Select this probe with the [`debug_tool`](../../reference/platformio-ini/env/debug-tool.md) option in [`platformio.ini`](../../reference/platformio-ini/index.md):

```ini
[env:myenv]
platform = ...
board = ...
debug_tool = olimex-arm-usb-ocd
```

To also upload firmware with this probe, set [`upload_protocol`](../../reference/platformio-ini/env/upload-protocol.md):

```ini
[env:myenv]
platform = ...
board = ...
debug_tool = olimex-arm-usb-ocd
upload_protocol = olimex-arm-usb-ocd
```

See also:

- [Debugging options](../../reference/platformio-ini/env/debug-options.md)
- [Upload options](../../reference/platformio-ini/env/upload-options.md)

## Drivers {#drivers}

| Operating system | Driver |
| --- | --- |
| Windows | - [Step-by-step guide: Drivers, Zadig, Wiring](https://community.platformio.org/t/esp32-pio-unified-debugger/4541/20) - [Video tutorial](https://www.hackster.io/brian-lough/use-the-platformio-debugger-on-the-esp32-using-an-esp-prog-f633b6) |
| macOS | macOS contains default FTDIUSBSerialDriver driver which conflicts with debug tools which are based on this chip. FTDI Chip company recommends removing this default driver from a system. Everything should work after system rebooting. See detailed instruction in official application note (Page 16, Section 4: Uninstalling FTDI Drivers on OS X) [AN134: FTDI Drivers Installation guide for MAC OS X](http://www.ftdichip.com/Support/Documents/AppNotes/AN_134_FTDI_Drivers_Installation_Guide_for_MAC_OSX.pdf) |
| Linux | Install the [udev rules](../../core/install/udev-rules.md). If you installed them before, update them to the latest version. |

## Wiring connections {#wiring-connections}

![](./img/generic_jtag_swd_connector.jpg)

| Olimex ARM-USB-OCD JTAG 20-Pin Connector | Board JTAG Pin | Description |
|---|---|---|
| 1 | VCC | Positive Supply Voltage — Power supply for JTAG interface drivers |
| 4 | GND | Digital ground |
| 5 | TDI | Test Data In pin |
| 7 | TMS | Test Mode State pin |
| 9 | TCK | JTAG Return Test Clock |
| 13 | TDO | Test Data Out pin |
| 3 | RESET | Connect this pin to the (active low) reset input of the target CPU (EN for ESP32) |

<!-- begin_platforms -->

## Platforms

| Name | Description |
|---|---|
| [CHIPS Alliance](../../hardware/platforms/chipsalliance.md) | The CHIPS Alliance develops high-quality, open source hardware designs relevant to silicon devices and FPGAs. |
| [Espressif 32](../../hardware/platforms/espressif32.mdx) | ESP32 is a series of low-cost, low-power system on a chip microcontrollers with integrated Wi-Fi and Bluetooth. ESP32 integrates an antenna switch, RF balun, power amplifier, low-noise receive amplifier, filters, and power management modules. |
| [OpenHW Group](../../hardware/platforms/openhw.md) | OpenHW Group is a not-for-profit, global organization that provides an infrastructure for hosting high quality open-source HW developments in line with industry best practices. The OpenHW CV32E40P RISC-V core is the first open-source core for high-volume chips verified with the state-of-the-art process required for high-integrity, commercial SoCs. |
| [SiFive](../../hardware/platforms/sifive.md) | SiFive brings the power of open source and software automation to the semiconductor industry, making it possible to develop new hardware faster and more affordably than ever before. |

## Frameworks

| Name | Description |
|---|---|
| [Arduino](../../hardware/frameworks/arduino.mdx) | Arduino Wiring-based Framework allows writing cross-platform software to control devices attached to a wide range of Arduino boards to create all kinds of creative coding, interactive objects, spaces or physical experiences. |
| [Espressif IoT Development Framework](../../hardware/frameworks/espidf.mdx) | Espressif IoT Development Framework. Official development framework for ESP32 chip |
| [Freedom E SDK](../../hardware/frameworks/freedom-e-sdk.mdx) | Open Source Software for Developing on the SiFive Freedom E Platform |
| [FreeRTOS](../../hardware/frameworks/freertos.md) | FreeRTOS is a real-time operating system kernel for embedded devices that has been ported to 40 microcontroller platforms. |
| [PULP Runtime Environment](../../hardware/frameworks/pulp-runtime.md) | Runtime Environment for Parallel Ultra Low Power platform |
| [PULP SDK](../../hardware/frameworks/pulp-sdk.md) | Software Development Kit for Parallel Ultra Low Power platform |
| [WD-Firmware](../../hardware/frameworks/wd-riscv-sdk.md) | The WD Firmware package contains Firmware applications and Processor Support Package (PSP) for various cores, alongside demos which support all features. |
| [Zephyr](../../hardware/frameworks/zephyr.mdx) | Zephyr is a new generation, scalable, optimized, secure RTOS for multiple hardware architectures |

## Boards

| Name | Platform | Debug | MCU | Frequency | Flash | RAM |
|---|---|---|---|---|---|---|
| [4D Systems GEN4-ESP32 16MB (ESP32S3-R8N16)](../../hardware/boards/espressif32/4d-systems-esp32s3-gen4-r8n16.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [AI Thinker ESP32-CAM](../../hardware/boards/espressif32/esp32cam.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ALKS ESP32](../../hardware/boards/espressif32/alksesp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [AZ-Delivery ESP-32 Dev Kit C V4](../../hardware/boards/espressif32/az-delivery-devkit-v4.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 520KB |
| [Adafruit ESP32 Feather](../../hardware/boards/espressif32/featheresp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Adafruit ESP32-S2 Feather Development Board](../../hardware/boards/espressif32/featheresp32-s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32 V2](../../hardware/boards/espressif32/adafruit-feather-esp32-v2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Adafruit Feather ESP32-C6](../../hardware/boards/espressif32/adafruit-feather-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S2](../../hardware/boards/espressif32/adafruit-feather-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S2 Reverse TFT](../../hardware/boards/espressif32/adafruit-feather-esp32s2-reversetft.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S2 TFT](../../hardware/boards/espressif32/adafruit-feather-esp32s2-tft.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S3 2MB PSRAM](../../hardware/boards/espressif32/adafruit-feather-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S3 No PSRAM](../../hardware/boards/espressif32/adafruit-feather-esp32s3-nopsram.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Adafruit Feather ESP32-S3 Reverse TFT](../../hardware/boards/espressif32/adafruit-feather-esp32s3-reversetft.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Adafruit Feather ESP32-S3 TFT](../../hardware/boards/espressif32/adafruit-feather-esp32s3-tft.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Adafruit FunHouse](../../hardware/boards/espressif32/adafruit-funhouse-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit ItsyBitsy ESP32](../../hardware/boards/espressif32/adafruit-itsybitsy-esp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Adafruit MagTag 2.9](../../hardware/boards/espressif32/adafruit-magtag29-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit MatrixPortal ESP32-S3](../../hardware/boards/espressif32/adafruit-matrixportal-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Adafruit Metro ESP32-S2](../../hardware/boards/espressif32/adafruit-metro-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit Metro ESP32-S3](../../hardware/boards/espressif32/adafruit-metro-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Adafruit QT Py ESP32](../../hardware/boards/espressif32/adafruit-qtpy-esp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Adafruit QT Py ESP32-C3](../../hardware/boards/espressif32/adafruit-qtpy-esp32c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Adafruit QT Py ESP32-S2](../../hardware/boards/espressif32/adafruit-qtpy-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Adafruit QT Py ESP32-S3 (4M Flash 2M PSRAM)](../../hardware/boards/espressif32/adafruit-qtpy-esp32s3-n4r2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Adafruit QT Py ESP32-S3 No PSRAM](../../hardware/boards/espressif32/adafruit-qtpy-esp32s3-nopsram.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Adafruit Qualia ESP32-S3 RGB666](../../hardware/boards/espressif32/adafruit-qualia-s3-rgb666.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Adafruit pyCamera S3](../../hardware/boards/espressif32/adafruit-camera-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Ai-Thinker ESP-C3-M1-I-Kit](../../hardware/boards/espressif32/esp32-c3-m1i-kit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Ai-Thinker NodeMCU-32S2 (ESP-12K)](../../hardware/boards/espressif32/nodemcu-32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [AirM2M CORE ESP32C3](../../hardware/boards/espressif32/airm2m-core-esp32c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Arduino Nano ESP32](../../hardware/boards/espressif32/arduino-nano-esp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [ArtronShop ATD1.47-S3](../../hardware/boards/espressif32/atd147-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [ArtronShop IOXESP32](../../hardware/boards/espressif32/ioxesp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ArtronShop IOXESP32PS](../../hardware/boards/espressif32/ioxesp32ps.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Arty FPGA Dev Kit](../../hardware/boards/sifive/e310-arty.md) | [SiFive](../../hardware/platforms/sifive.md) | On-board | FE310 | 450MHz | 16MB | 256MB |
| [Aventen S3 Sync](../../hardware/boards/espressif32/aventen-s3-sync.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [BPI-Leaf-S3](../../hardware/boards/espressif32/bpi-leaf-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Blinker WiFiduino32S3](../../hardware/boards/espressif32/wifiduino32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Blinker WiFiduinoV2 (ESP32-C3)](../../hardware/boards/espressif32/wifiduino32c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Connaxio's Espoir](../../hardware/boards/espressif32/connaxio-espoir.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Cytron Maker Feather AIoT S3](../../hardware/boards/espressif32/cytron-maker-feather-aiot-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [D-duino-32](../../hardware/boards/espressif32/d-duino-32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [DFRobot Beetle ESP32-C3](../../hardware/boards/espressif32/dfrobot-beetle-esp32c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [DFRobot Beetle ESP32-C6](../../hardware/boards/espressif32/dfrobot-beetle-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [DFRobot Edge101 IOT Controller](../../hardware/boards/espressif32/dfrobot-edge101.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 320KB |
| [DFRobot FireBeetle 2 ESP32-C6](../../hardware/boards/espressif32/dfrobot-firebeetle2-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [DFRobot Firebeetle 2 ESP32-C5](../../hardware/boards/espressif32/dfrobot-firebeetle2-esp32c5.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C5 | 240MHz | 4MB | 320KB |
| [DFRobot Firebeetle 2 ESP32-E](../../hardware/boards/espressif32/dfrobot-firebeetle2-esp32e.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [DFRobot Firebeetle 2 ESP32-S3](../../hardware/boards/espressif32/dfrobot-firebeetle2-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [DFRobot LoRaWAN ESP32-S3](../../hardware/boards/espressif32/dfrobot-lorawan-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [DFRobot Romeo ESP32-S3](../../hardware/boards/espressif32/dfrobot-romeo-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [DOIT ESP32 DEVKIT V1](../../hardware/boards/espressif32/esp32doit-devkit-v1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [DOIT ESPduino32](../../hardware/boards/espressif32/esp32doit-espduino.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Deneyap Kart](../../hardware/boards/espressif32/deneyapkart.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Deneyap Kart 1A](../../hardware/boards/espressif32/deneyapkart1a.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Deneyap Kart 1A v2](../../hardware/boards/espressif32/deneyapkart1av2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Deneyap Kart G](../../hardware/boards/espressif32/deneyapkartg.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Deneyap Mini](../../hardware/boards/espressif32/deneyapmini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Deneyap Mini v2](../../hardware/boards/espressif32/deneyapminiv2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Department of Alchemy MiniMain ESP32-S2](../../hardware/boards/espressif32/minimain-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Digilent Nexys A7](../../hardware/boards/openhw/nexys-a7.md) | [OpenHW Group](../../hardware/platforms/openhw.md) | On-board |  | 320MHz | 16MB | 1.16MB |
| [Dongsen Tech Pocket 32](../../hardware/boards/espressif32/pocket-32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ESP32 FM DevKit](../../hardware/boards/espressif32/fm-devkit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ESP32 Pico Kit](../../hardware/boards/espressif32/pico32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ESP32-S3 PowerFeather](../../hardware/boards/espressif32/esp32s3-powerfeather.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [ESP32S3 CAM LCD](../../hardware/boards/espressif32/esp32s3camlcd.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [ESP32vn IoT Uno](../../hardware/boards/espressif32/esp32vn-iot-uno.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ESPectro32](../../hardware/boards/espressif32/espectro32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [ESPino32](../../hardware/boards/espressif32/espino32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmControl USB-C](../../hardware/boards/espressif32/ftswarmcontrolusbc.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmControl USBMicro](../../hardware/boards/espressif32/ftswarmcontrolusbmicro.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmDuino](../../hardware/boards/espressif32/ftswarmduino.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmJST](../../hardware/boards/espressif32/ftswarmjst.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmPwrDrive](../../hardware/boards/espressif32/ftswarmpwrdrive.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [Elektrofuzzis ftSwarmXL](../../hardware/boards/espressif32/ftswarmxl.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [EspinalLab ATMegaZero ESP32-S2](../../hardware/boards/espressif32/atmegazero-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 16MB | 320KB |
| [Espressif ESP-WROVER-KIT](../../hardware/boards/espressif32/esp-wrover-kit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32 | 240MHz | 4MB | 320KB |
| [Espressif ESP32 Dev Module](../../hardware/boards/espressif32/esp32dev.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Espressif ESP32-C3-DevKitC-02](../../hardware/boards/espressif32/esp32-c3-devkitc-02.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Espressif ESP32-C3-DevKitM-1](../../hardware/boards/espressif32/esp32-c3-devkitm-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Espressif ESP32-C5-DevKitC-1](../../hardware/boards/espressif32/esp32-c5-devkitc-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C5 | 240MHz | 4MB | 320KB |
| [Espressif ESP32-C6-DevKitM-1](../../hardware/boards/espressif32/esp32-c6-devkitm-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [Espressif ESP32-H2-DevKitM-1](../../hardware/boards/espressif32/esp32-h2-devkitm-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32H2 | 96MHz | 4MB | 320KB |
| [Espressif ESP32-S2-Kaluga-1 Kit](../../hardware/boards/espressif32/esp32-s2-kaluga-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S2 | 240MHz | 4MB | 320KB |
| [Espressif ESP32-S2-Saola-1](../../hardware/boards/espressif32/esp32-s2-saola-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Espressif ESP32-S3-Box](../../hardware/boards/espressif32/esp32s3box.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Espressif ESP32-S3-DevKitC-1-N8 (8 MB QD, No PSRAM)](../../hardware/boards/espressif32/esp32-s3-devkitc-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [Espressif ESP32-S3-DevKitM-1](../../hardware/boards/espressif32/esp32-s3-devkitm-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [Espressif ESP32-S3-USB-OTG](../../hardware/boards/espressif32/esp32s3usbotg.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [FireBeetle-ESP32](../../hardware/boards/espressif32/firebeetle32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 520KB |
| [Franzininho WiFi](../../hardware/boards/espressif32/franzininho-wifi-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Franzininho WiFi Board](../../hardware/boards/espressif32/esp32-s2-franzininho.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Franzininho WiFi MSC](../../hardware/boards/espressif32/franzininho-wifi-msc-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Freenove ESP32-S3 WROOM N8R8 (8MB Flash / 8MB PSRAM)](../../hardware/boards/espressif32/freenove-esp32-s3-wroom.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [Freenove ESP32-Wrover](../../hardware/boards/espressif32/freenove-esp32-wrover.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Frog Board ESP32](../../hardware/boards/espressif32/frogboard.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Geekble nano ESP32-S3](../../hardware/boards/espressif32/geekble-nano-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [HONEYLemon](../../hardware/boards/espressif32/honeylemon.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Heltec Capsule Sensor v3](../../hardware/boards/espressif32/heltec-capsule-sensor-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Vision Master E213](../../hardware/boards/espressif32/heltec-vision-master-e213.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Vision Master E290](../../hardware/boards/espressif32/heltec-vision-master-e290.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Vision Master T190](../../hardware/boards/espressif32/heltec-vision-master-t190.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec WiFi Kit 32 (V3)](../../hardware/boards/espressif32/heltec-wifi-kit-32-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec WiFi LoRa 32](../../hardware/boards/espressif32/heltec-wifi-lora-32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Heltec WiFi LoRa 32 (V2)](../../hardware/boards/espressif32/heltec-wifi-lora-32-v2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Heltec WiFi LoRa 32 (V3)](../../hardware/boards/espressif32/heltec-wifi-lora-32-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec WiFi LoRa 32 v4](../../hardware/boards/espressif32/heltec-wifi-lora-32-v4.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Heltec Wireless Bridge](../../hardware/boards/espressif32/heltec-wireless-bridge.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Paper](../../hardware/boards/espressif32/heltec-wireless-paper.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Shell v3](../../hardware/boards/espressif32/heltec-wireless-shell-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Stick](../../hardware/boards/espressif32/heltec-wireless-stick.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Stick Lite v3](../../hardware/boards/espressif32/heltec-wireless-stick-lite-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Stick v3](../../hardware/boards/espressif32/heltec-wireless-stick-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Heltec Wireless Tracker](../../hardware/boards/espressif32/heltec-wireless-tracker.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Hornbill ESP32 Dev](../../hardware/boards/espressif32/hornbill32dev.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Hornbill ESP32 Minima](../../hardware/boards/espressif32/hornbill32minima.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [IoTaaP Magnolia](../../hardware/boards/espressif32/iotaap-magnolia.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Kinetic Dynamics Nebula S3](../../hardware/boards/espressif32/nebulas3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [LOGISENSES Senses Weizen](../../hardware/boards/espressif32/sensesiot-weizen.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Lilka v2](../../hardware/boards/espressif32/lilka-v2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [LilyGo T-Display-S3](../../hardware/boards/espressif32/lilygo-t-display-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [LilyGo T3-S3](../../hardware/boards/espressif32/lilygo-t3-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Lion:Bit Dev Board](../../hardware/boards/espressif32/lionbit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Lion:Bit S3 STEM Dev Board](../../hardware/boards/espressif32/lionbits3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [M5Stack AtomS3](../../hardware/boards/espressif32/m5stack-atoms3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [M5Stack Capsule](../../hardware/boards/espressif32/m5stack-capsule.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [M5Stack Cardputer](../../hardware/boards/espressif32/m5stack-cardputer.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [M5Stack CoreS3](../../hardware/boards/espressif32/m5stack-cores3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [M5Stack Dial](../../hardware/boards/espressif32/m5stack-dial.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [M5Stack DinMeter](../../hardware/boards/espressif32/m5stack-dinmeter.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [M5Stack M5Paper](../../hardware/boards/espressif32/m5stack-paper.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 4.31MB |
| [M5Stack NanoC6](../../hardware/boards/espressif32/m5stack-nanoc6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [M5Stack PoE CAM](../../hardware/boards/espressif32/m5stack-poe-cam.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [M5Stack Stamp-C3](../../hardware/boards/espressif32/m5stack-stamp-c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [M5Stack StampS3](../../hardware/boards/espressif32/m5stack-stamps3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [M5Stack StickC](../../hardware/boards/espressif32/m5stick-c.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [M5Stack StickC-Plus](../../hardware/boards/espressif32/m5stack-stickc-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [M5Stack StickC-Plus2](../../hardware/boards/espressif32/m5stack-stickc-plus2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [M5Stack Tough](../../hardware/boards/espressif32/m5stack-tough.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 4.31MB |
| [M5Stack Unit CAM](../../hardware/boards/espressif32/m5stack-unit-cam.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [M5Stack Unit CamS3](../../hardware/boards/espressif32/m5stack-unit-cams3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [MH ET LIVE ESP32DevKIT](../../hardware/boards/espressif32/mhetesp32devkit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [MH ET LIVE ESP32MiniKit](../../hardware/boards/espressif32/mhetesp32minikit.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [MakerAsia KB32-FT](../../hardware/boards/espressif32/kb32-ft.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [MotorGo Mini 1 (ESP32-S3)](../../hardware/boards/espressif32/motorgo-mini-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Munich Labs RedPill ESP32-S3](../../hardware/boards/espressif32/redpill-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Namino Arancio](../../hardware/boards/espressif32/namino-arancio.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Namino Rosso](../../hardware/boards/espressif32/namino-rosso.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Node32s](../../hardware/boards/espressif32/node32s.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [NodeMCU-32S](../../hardware/boards/espressif32/nodemcu-32s.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-C3-DevKit-Lipo](../../hardware/boards/espressif32/esp32c3-devkitlipo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [OLIMEX ESP32-C6-EVB](../../hardware/boards/espressif32/esp32c6-evb.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [OLIMEX ESP32-DevKit-LiPo](../../hardware/boards/espressif32/esp32-devkitlipo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-EVB](../../hardware/boards/espressif32/esp32-evb.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-GATEWAY](../../hardware/boards/espressif32/esp32-gateway.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-S2-DevKit-Lipo](../../hardware/boards/espressif32/esp32s2-devkitlipo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-S2-DevKit-Lipo-USB](../../hardware/boards/espressif32/esp32s2-devkitlipo-usb.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-S3-DevKit-Lipo](../../hardware/boards/espressif32/esp32s3-devkitlipo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [OLIMEX ESP32-SBC-FABGL](../../hardware/boards/espressif32/esp32-sbc-fabgl.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Pycom LoPy](../../hardware/boards/espressif32/lopy.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Pycom LoPy4](../../hardware/boards/espressif32/lopy4.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 1.25MB |
| [Pycom WiPy3](../../hardware/boards/espressif32/wipy3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 1.25MB |
| [RVfpga: Digilent Nexys A7](../../hardware/boards/chipsalliance/swervolf-nexys.md) | [CHIPS Alliance](../../hardware/platforms/chipsalliance.md) | On-board |  | 320MHz | 16MB | 1.16MB |
| [RYMCU ESP32-C3-DevKitM-1](../../hardware/boards/espressif32/rymcu-esp32-c3-devkitm-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [RYMCU ESP32-DevKitC](../../hardware/boards/espressif32/rymcu-esp32-devkitc.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [RYMCU ESP32-S3-DevKitC-1-N8R2 (8 MB QD, 2 MB PSRAM)](../../hardware/boards/espressif32/rymcu-esp32-s3-devkitc-1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [SG-O AirMon](../../hardware/boards/espressif32/sg-o-airmon.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [SQFMI Watchy v2.0](../../hardware/boards/espressif32/watchy.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Seeed Studio Edgebox-ESP-100](../../hardware/boards/espressif32/edgebox-esp-100.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Seeed Studio XIAO ESP32C3](../../hardware/boards/espressif32/seeed-xiao-esp32c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Seeed Studio XIAO ESP32C6](../../hardware/boards/espressif32/seeed-xiao-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [Seeed Studio XIAO ESP32S3](../../hardware/boards/espressif32/seeed-xiao-esp32s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Silicognition wESP32](../../hardware/boards/espressif32/wesp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Smart Bee Data Logger](../../hardware/boards/espressif32/bee-data-logger.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Smart Bee Motion](../../hardware/boards/espressif32/bee-motion.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Smart Bee Motion Mini](../../hardware/boards/espressif32/bee-motion-mini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Smart Bee Motion S3](../../hardware/boards/espressif32/bee-motion-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Smart Bee S3](../../hardware/boards/espressif32/bee-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [SparkFun ESP32 IoT RedBoard](../../hardware/boards/espressif32/sparkfun-esp32-iot-redboard.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [SparkFun ESP32 Thing](../../hardware/boards/espressif32/esp32thing.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [SparkFun ESP32 Thing Plus](../../hardware/boards/espressif32/esp32thing-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 320KB |
| [SparkFun ESP32 Thing Plus C](../../hardware/boards/espressif32/sparkfun-esp32s2-thing-plus-c.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 320KB |
| [SparkFun ESP32-C5 Thing Plus](../../hardware/boards/espressif32/sparkfun-esp32c5-thing-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C5 | 240MHz | 8MB | 320KB |
| [SparkFun ESP32-S2 Thing Plus](../../hardware/boards/espressif32/sparkfun-esp32s2-thing-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [SparkFun ESP32-S3 Thing Plus](../../hardware/boards/espressif32/sparkfun-esp32s3-thing-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [SparkFun LoRa Gateway 1-Channel](../../hardware/boards/espressif32/sparkfun-lora-gateway-1-channel.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [TAMC DPU ESP32](../../hardware/boards/espressif32/dpu-esp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [TAMC Termod S3](../../hardware/boards/espressif32/tamc-termod-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [TTGO LoRa32-OLED V1](../../hardware/boards/espressif32/ttgo-lora32-v1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [TTGO LoRa32-OLED V2](../../hardware/boards/espressif32/ttgo-lora32-v2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [TTGO LoRa32-OLED v2.1.6](../../hardware/boards/espressif32/ttgo-lora32-v21.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [TTGO T-Beam](../../hardware/boards/espressif32/ttgo-t-beam.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 1.25MB |
| [TTGO T-OI PLUS RISC-V ESP32-C3](../../hardware/boards/espressif32/ttgo-t-oi-plus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [TTGO T1](../../hardware/boards/espressif32/ttgo-t1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [TTGO T7 V1.4 Mini32](../../hardware/boards/espressif32/ttgo-t7-v14-mini32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 1.25MB |
| [ThingPulse ePulse Feather](../../hardware/boards/espressif32/thingpulse-epulse-feather.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 8MB | 320KB |
| [ThingPulse ePulse Feather C6](../../hardware/boards/espressif32/thingpulse-epulse-feather-c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [Trueverit ESP32 Universal IoT Driver](../../hardware/boards/espressif32/trueverit-iot-driver.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Trueverit ESP32 Universal IoT Driver MK II](../../hardware/boards/espressif32/trueverit-iot-driver-mk2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Trueverit ESP32 Universal IoT Driver MK III](../../hardware/boards/espressif32/trueverit-iot-driver-mk3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Unexpected Maker BLING](../../hardware/boards/espressif32/um-bling.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Unexpected Maker EdgeS3\[D\]](../../hardware/boards/espressif32/um-edges3-d.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Unexpected Maker FeatherS2](../../hardware/boards/espressif32/um-feathers2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 16MB | 320KB |
| [Unexpected Maker FeatherS2 Neo](../../hardware/boards/espressif32/um-feathers2-neo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Unexpected Maker FeatherS3](../../hardware/boards/espressif32/um-feathers3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Unexpected Maker FeatherS3 Neo](../../hardware/boards/espressif32/um-feathers3neo.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Unexpected Maker NanoS3](../../hardware/boards/espressif32/um-nanos3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Unexpected Maker OMGS3](../../hardware/boards/espressif32/um-omgs3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Unexpected Maker PROS3](../../hardware/boards/espressif32/um-pros3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Unexpected Maker RMP](../../hardware/boards/espressif32/um-rmp.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Unexpected Maker SQUIXL](../../hardware/boards/espressif32/um-squixl.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Unexpected Maker TinyC6](../../hardware/boards/espressif32/um-tinyc6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 8MB | 320KB |
| [Unexpected Maker TinyS2](../../hardware/boards/espressif32/um-tinys2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [Unexpected Maker TinyS3](../../hardware/boards/espressif32/um-tinys3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Valetron Systems VALTRACK-V4MVF](../../hardware/boards/espressif32/valtrack-v4-mfw-esp32-c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Valetron Systems VALTRACK-V4VTS](../../hardware/boards/espressif32/valtrack-v4-vts-esp32-c3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [VintLabs ESP32 Devkit](../../hardware/boards/espressif32/vintlabs-devkit-v1.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS D1 MINI ESP32](../../hardware/boards/espressif32/wemos-d1-mini32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS D1 R32](../../hardware/boards/espressif32/wemos-d1-uno32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN C3 Mini](../../hardware/boards/espressif32/lolin-c3-mini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [WEMOS LOLIN D32](../../hardware/boards/espressif32/lolin-d32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN D32 PRO](../../hardware/boards/espressif32/lolin-d32-pro.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN S2 Mini](../../hardware/boards/espressif32/lolin-s2-mini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN S2 PICO](../../hardware/boards/espressif32/lolin-s2-pico.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN S3](../../hardware/boards/espressif32/lolin-s3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [WEMOS LOLIN S3 Mini](../../hardware/boards/espressif32/lolin-s3-mini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN S3 PRO](../../hardware/boards/espressif32/lolin-s3-pro.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [WEMOS LOLIN32](../../hardware/boards/espressif32/lolin32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [WEMOS LOLIN32 Lite](../../hardware/boards/espressif32/lolin32-lite.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Waveshare ESP32-C3-Zero](../../hardware/boards/espressif32/waveshare-esp32c3-zero.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [Waveshare ESP32-C5-LCD-1.47](../../hardware/boards/espressif32/waveshare-esp32-c5-lcd-1-47.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C5 | 240MHz | 4MB | 320KB |
| [Waveshare ESP32-C5-Zero](../../hardware/boards/espressif32/waveshare-esp32-c5-zero.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C5 | 240MHz | 4MB | 320KB |
| [Waveshare ESP32-C6-Zero](../../hardware/boards/espressif32/waveshare-esp32-c6-zero.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [Waveshare ESP32-S3-LCD-1.46](../../hardware/boards/espressif32/waveshare-esp32-s3-lcd-146.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-LCD-1.47](../../hardware/boards/espressif32/waveshare-esp32-s3-lcd-147.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-LCD-1.69](../../hardware/boards/espressif32/waveshare-esp32-s3-lcd-169.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-LCD-1.85](../../hardware/boards/espressif32/waveshare-esp32-s3-lcd-185.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Matrix](../../hardware/boards/espressif32/waveshare-esp32-s3-matrix.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [Waveshare ESP32-S3-RGB-Matrix](../../hardware/boards/espressif32/waveshare-esp32-s3-rgb-matrix.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 32MB | 320KB |
| [Waveshare ESP32-S3-Relay-6CH](../../hardware/boards/espressif32/waveshare-esp32-s3-relay-6ch.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-1.43](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-143.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-1.64](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-164.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-1.8](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-18.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-1.91](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-191.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-2.06](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-206.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 32MB | 320KB |
| [Waveshare ESP32-S3-Touch-AMOLED-2.41](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-amoled-241.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-1.28 (16 MB QD, 2MB PSRAM)](../../hardware/boards/espressif32/waveshare-esp32s3-touch-lcd-128.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-1.46](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-146.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-1.69](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-169.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-1.85](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-185.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-1.85-BOX](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-185-box.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-2.1](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-21.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-2.8](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-28.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-4](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-4.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-4.3](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-43.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-4.3B](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-43b.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-4.3C](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-43c.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-5](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-5.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-5B](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-5b.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-7](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-7.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [Waveshare ESP32-S3-Touch-LCD-7C-BOX](../../hardware/boards/espressif32/waveshare-esp32-s3-touch-lcd-7c.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 32MB | 320KB |
| [Waveshare ESP32-S3-Zero](../../hardware/boards/espressif32/waveshare-esp32-s3-zero.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [WeAct Studio ESP32C3CoreBoard](../../hardware/boards/espressif32/weactstudio-esp32c3coreboard.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 384KB | 400KB |
| [WeMos WiFi and Bluetooth Battery](../../hardware/boards/espressif32/wemosbat.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [Wireless-Tag WT32-ETH01 Ethernet Module](../../hardware/boards/espressif32/wt32-eth01.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [XinaBox CW02](../../hardware/boards/espressif32/xinabox-cw02.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [YelloByte YB-ESP32-S3-AMP](../../hardware/boards/espressif32/yb-esp32s3-amp.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [YelloByte YB-ESP32-S3-AMP (v2)](../../hardware/boards/espressif32/yb-esp32s3-amp-v2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [YelloByte YB-ESP32-S3-AMP (v3)](../../hardware/boards/espressif32/yb-esp32s3-amp-v3.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [YelloByte YB-ESP32-S3-DAC](../../hardware/boards/espressif32/yb-esp32s3-dac.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [YelloByte YB-ESP32-S3-DRV](../../hardware/boards/espressif32/yb-esp32s3-drv.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [YelloByte YB-ESP32-S3-ETH](../../hardware/boards/espressif32/yb-esp32s3-eth.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 4MB | 320KB |
| [YelloByte YB-ESP32-S3-RS485](../../hardware/boards/espressif32/yb-esp32s3-rs485.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 8MB | 320KB |
| [cezerio dev ESP32C6](../../hardware/boards/espressif32/cezerio-dev-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [cezerio mini dev ESP32C6](../../hardware/boards/espressif32/cezerio-mini-dev-esp32c6.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C6 | 160MHz | 4MB | 320KB |
| [ftSwarmRC](../../hardware/boards/espressif32/ftswarmrc.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 4MB | 320KB |
| [ftSwarmRS](../../hardware/boards/espressif32/ftswarmrs.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | On-board | ESP32S3 | 240MHz | 8MB | 320KB |
| [microS2](../../hardware/boards/espressif32/micros2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 16MB | 320KB |
| [oddWires IoT-Bus Io](../../hardware/boards/espressif32/iotbusio.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [oddWires IoT-Bus Proteus](../../hardware/boards/espressif32/iotbusproteus.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [senseBox MCU-S2 ESP32-S2](../../hardware/boards/espressif32/sensebox-mcu-esp32s2.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S2 | 240MHz | 4MB | 320KB |
| [uPesy EDU ESP32](../../hardware/boards/espressif32/upesy-edu-esp32.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [uPesy ESP32 Wroom DevKit](../../hardware/boards/espressif32/upesy-wroom.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [uPesy ESP32 Wrover DevKit](../../hardware/boards/espressif32/upesy-wrover.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 16MB | 320KB |
| [uPesy ESP32C3 Basic](../../hardware/boards/espressif32/upesy-esp32c3-basic.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [uPesy ESP32C3 Mini](../../hardware/boards/espressif32/upesy-esp32c3-mini.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32C3 | 160MHz | 4MB | 320KB |
| [uPesy ESP32S3 Basic](../../hardware/boards/espressif32/upesy-esp32s3-basic.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 16MB | 320KB |
| [unPhone 7](../../hardware/boards/espressif32/unphone7.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32 | 240MHz | 4MB | 320KB |
| [unPhone 8](../../hardware/boards/espressif32/unphone8.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 7.94MB | 2.31MB |
| [unPhone 9](../../hardware/boards/espressif32/unphone9.md) | [Espressif 32](../../hardware/platforms/espressif32.mdx) | External | ESP32S3 | 240MHz | 7.94MB | 8.31MB |
