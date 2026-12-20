# Battery case for the Waveshare ESP32-C5-Touch-LCD-3.5 (translucent)

Both versions side by side, with all the photos: [main page](../README.md).

A deeper rear shell for the Waveshare ESP32-C5-Touch-LCD-3.5. It replaces the stock back and adds room for a 3000 mAh battery, the speaker and two antenna jacks. One printed piece, no supports, no glue.

<img src="Photos/1%20Front%20-%20V8.13%20neon%20green.jpg" alt="Translucent V8.13 in Prusament PETG Transparent Neon Green, front, with both antennas on" width="300">

**The three buttons are a separate part.** Print `Files/2 TPU keypad (0.4 mm nozzle)/WS35_Keypad_TPU.3mf` in TPU with a 0.4 mm nozzle. The case has only openings without it.

| | |
| --- | --- |
| Case version | V8.13 translucent, for a 0.8 mm nozzle |
| Outside size | 63.67 × 95.11 × 25 mm (the stock outline, 11 mm deeper) |
| Printed parts | 1 case, 1 TPU keypad (the buttons), 2 antenna nut covers (optional) |
| Case print time | About 54 min (slicer estimate) |
| Case filament | About 26 g PETG (slicer estimate) |
| Supports | None |

## Photos

Translucent V8.13 in two filaments.

| | Neon green | Translucent gray |
| --- | --- | --- |
| Front | <img src="Photos/1%20Front%20-%20V8.13%20neon%20green.jpg" alt="Front, neon green V8.13" width="225"> | <img src="Photos/7%20Front%20-%20V8.13%20translucent%20gray.jpg" alt="Front, translucent gray V8.13" width="225"> |
| Button side | <img src="Photos/2%20Button%20side%20-%20V8.13%20neon%20green.jpg" alt="Button side, neon green V8.13" width="300"> | <img src="Photos/8%20Button%20side%20-%20V8.13%20translucent%20gray.jpg" alt="Button side, translucent gray V8.13" width="300"> |
| Plain side | <img src="Photos/6%20Plain%20side%20-%20V8.13%20neon%20green.jpg" alt="Plain side, neon green V8.13" width="300"> | <img src="Photos/12%20Plain%20side%20-%20V8.13%20translucent%20gray.jpg" alt="Plain side, translucent gray V8.13" width="300"> |
| USB end | <img src="Photos/3%20USB%20end%20-%20V8.13%20neon%20green.jpg" alt="USB end, neon green V8.13" width="300"> | <img src="Photos/9%20USB%20end%20-%20V8.13%20translucent%20gray.jpg" alt="USB end, translucent gray V8.13" width="300"> |
| Antenna end | <img src="Photos/5%20Antenna%20end%20-%20V8.13%20neon%20green.jpg" alt="Antenna end, neon green V8.13" width="300"> | <img src="Photos/11%20Antenna%20end%20-%20V8.13%20translucent%20gray.jpg" alt="Antenna end, translucent gray V8.13" width="300"> |

Inside the translucent gray case, with the battery and both antenna cables in:

<img src="Photos/10%20Inside%20-%20V8.13%20translucent%20gray%2C%20battery%20and%20antenna%20cables.jpg" alt="Inside the translucent gray V8.13 case" width="178">

## What you need

| Part | Notes |
| --- | --- |
| [Waveshare ESP32-C5-Touch-LCD-3.5](https://www.waveshare.com/product/esp32-related/boards-kits/esp32-c5/esp32-c5-touch-lcd-3.5.htm) | Its four stock screws and its speaker (15 × 11 × 4 mm) are reused. |
| [MakerNova 3000 mAh LiPo, JST 1.25](https://makernova.io/products/makernova-3000mah-rechargeable-battery-with-jst-1-25-connector-for-meshtastic-heltec-lilygo-arduino-and-other-devices) | Size 103665. Listed as 65 × 36 × 10 mm; the case was designed around a cell measuring about 65.7 × 35.6 × 9.9 mm. The board's socket is MX1.25, 2-pin. **Check that red and black match the board's markings before plugging in** |
| [Waveshare LC76G GNSS module](https://www.waveshare.com/lc76g-gnss-module.htm) | Goes in with tape and four wires; see "Add GPS" |
| GPS antenna, SMA male (centre pin) | [TAN1216Q18](https://www.aliexpress.us/item/3256809648357838.html). **Pick the "TAN1216Q18" option**; the listing sells seven. Seller's figures: 50 × 18.5 mm, 12 g, GPS L1/L5, BDS B1/B2, Galileo E1/E5 |
| Wi-Fi antenna, RP-SMA male (no centre pin) | [Eightwood dual-band 2.4/5 GHz](https://www.amazon.com/dp/B0B42FR25T) |
| Wi-Fi pigtail, U.FL (IPEX 1) to **RP-SMA** female bulkhead | [Ahoaepy XC101, 5-pack](https://www.amazon.com/dp/B0DZTWHNFY), 6 in (15 cm), 1.13 mm cable. The jack has a centre pin. For a 6.6 mm hole, 8 mm nut |
| GPS pigtail, U.FL to **SMA** female bulkhead | [HiLetgo, 5-pack](https://www.amazon.com/dp/B01HXU1PKS), 6 in (15 cm). The jack has a hole and takes the GPS antenna's centre pin. For a 6.6 mm hole, 8 mm nut |
| 4 × rubber hole plugs | [uxcell black rubber stoppers, 32-pack](https://www.amazon.com/dp/B0D3TJVD7D), sold for 4 to 4.3 mm holes. They push into the four screw wells and are the feet on this build. No adhesive |
| 4 × 90° header pins | They carry the GPS wires into the board's GPIO header |
| Heat-shrink tubing | Thin; it covers each soldered pin |
| Thin double-sided tape | Holds the GPS module, and the battery in its pocket. The build used [Pimoys clear double-sided phone repair tape](https://www.amazon.com/dp/B08HK21CHQ), 2 mm and 3 mm rolls |

**SMA and RP-SMA are not the same.** They screw together but do not connect. Two holes never touch, so the signal is mostly lost; two pins collide and can damage the jack. Each joint needs one pin and one hole: check both before you buy. If your Wi-Fi antenna has a centre pin (SMA male), use a U.FL to SMA female pigtail instead.

**Label the two pigtails** "Wi-Fi" and "GPS" before you fit them. The jacks look almost the same, and swapping them loses both signals.

**Filament:** Translucent PETG (developed with Prusament PETG Transparent Neon Green) for the case; TPU for the keypad; PETG for the covers.

**Tools:** small screwdriver, 8 mm wrench, tweezers, soldering iron and solder, wire cutters and strippers, and a heat gun or lighter for the heat-shrink tubing.

## Print it

**You need two nozzles:** 0.8 mm for the case, 0.4 mm for the keypad and covers. The keypad has 0.3 mm membranes.

| Part | File |
| --- | --- |
| Case | `Files/1 Case/WS35 Case V8.13 - TRANSLUCENT - 0.8 mm nozzle.3mf` (STEP alongside) |
| Keypad (the buttons) | `Files/2 TPU keypad (0.4 mm nozzle)/WS35_Keypad_TPU.3mf` |
| Covers | `Files/3 Antenna nut covers (optional, 0.4 mm nozzle)/`: Wi-Fi 12.0 mm, GPS 19.0 mm |

| Setting | Case | Keypad |
| --- | --- | --- |
| Printer | Bambu Lab P2S, 0.8 mm nozzle | Bambu Lab P2S, 0.4 mm nozzle |
| Process | 0.24mm Balanced Quality @BBL P2S 0.8 nozzle | 0.16mm Standard @BBL P2S |
| Filament preset | Bambu PETG Translucent @BBL P2S 0.8 nozzle, stock (245 °C, first layer 250 °C) | Generic TPU @BBL P2S, stock (240 °C) |
| Layer height | 0.24 mm | 0.16 mm |
| Walls | 2, Arachne, outer wall 40 mm/s | 2, Classic, outer wall 40 mm/s |
| Infill | 100% | 15% |
| Seam | 10 mm scarf at one corner. The file paints it, plus three short seams kept out of sight: inside two small holes at the USB end and on the inside of the wall between the antenna jacks | Aligned |
| Bridges | Thick bridges off, bridge speed 15 mm/s | Stock |
| Avoid crossing walls | On | Off |
| Plate | Smooth PEI (High Temp Plate), 70 °C | Textured PEI, 35 °C |
| Supports | None | None |

The 3MF files carry these settings. Print the case back-down, as it sits on the plate. Print the covers hex end down in PETG.

Tips:

- **Dry the PETG first.** Damp PETG strings across the openings.
- **Use the Bambu PETG Translucent preset**, even with another brand; it worked here with Prusament. On the 0.8 mm nozzle, Generic PETG printed cloudy with white specks.
- **Do not sync AMS filaments into the project.** That can swap the preset.

## Put it together

1. **Open the display.** Remove the four screws and lift off the stock back. Keep the screws.
2. **Take out the stock battery and antenna.** Unplug the stock 500 mAh battery and take it off the board. Unplug the stock stick-on antenna from the radio module and take it off too.
3. **Add the GPS module** now, while the board is open. Follow "Add GPS" below, then come back here.
4. **Fit the antenna jacks** from the inside, through the two holes at the antenna end. Lock washer and nut go outside. Tighten until the jack cannot spin.
5. **Seat the keypad** in the three button openings from the inside, keys pointing out.
6. **Place the speaker** in its frame, grille down over the slots.
7. **Place the battery** in its pocket, against the button wall. The pocket is snug: 65.0 mm long. A strip of double-sided tape under it keeps it in place.
8. **Connect** the speaker to SPK and the battery to BAT; check the battery's red and black against the board's markings first. Plug the Wi-Fi pigtail into the radio module, where the stock antenna was, and the GPS pigtail into the LC76G, where its ceramic antenna was.
9. **Close it,** USB-C toward the USB opening. Check that no wire is pinched.
10. **Screw it shut** with the four stock screws. Snug only.
11. **Finish:** push a rubber plug into each screw well, then nut covers, then antennas.

**Check it:** the USB-C cord seats fully, the microSD card goes in and out, all three buttons click, and the screen sits flat in the rim.

## If something is off

| Problem | Try |
| --- | --- |
| Cloudy or speckled walls | Check that the filament preset is Bambu PETG Translucent and the nozzle is 0.8 mm |
| Rough tops on the openings | Keep Thick bridges off and bridge speed at 15 mm/s |
| A visible line at one corner | That is the seam. It is there on purpose |

## Add GPS

Do this with the stock back off and the stock battery out (build steps 1 and 2). The parts and tools are in the lists above.

1. Unplug the LC76G's ceramic antenna and take it off. The bare module is thin enough to fit.
2. Use the cable that came with the module. Keep four wires and remove the other four (TX, RX, PPS, RST).
3. Solder each of the four wires to a 90° header pin. Slide heat-shrink tubing over each joint, covering the bare wire and the soldered end of the pin, and shrink it so the joints can't touch each other.
4. Tape the module to the bare silver area on the back of the board, where the stock battery sat. It sits lower than the GPIO header.
5. Plug the four wires into the GPIO header:

| LC76G | Board |
| --- | --- |
| VCC | 3V3 |
| GND | GND (G) |
| SDA | SDA |
| SCL | SCL |

6. The GPS pigtail plugs into the module where the ceramic antenna was. Do that when you connect the cables in the case.

Your firmware has to support the LC76G over I2C.

![LC76G with its ceramic antenna, the board with its bare silver area, and the stock battery](../Photos/GPS%201%20-%20board%20and%20LC76G%20before.jpg)

![Back of the board with the LC76G in the silver area and its four wires on the GPIO header](../Photos/GPS%202%20-%20board%20back%2C%20LC76G%20wired%20to%20the%20header.jpg)

## Firmware

Firmware for this board, each with a web flasher:

- [Lookout](https://github.com/slickrick773/lookout) ([web flasher](https://slickrick773.github.io/lookout/))
- [Skinwalker](https://github.com/slickrick773/skinwalker) ([web flasher](https://slickrick773.github.io/skinwalker/))

Board support: [ESP32-C5-BSP](https://github.com/slickrick773/ESP32-C5-BSP).

The firmware is GPL-3.0 and the board support is MIT. The license below covers the case files only.

## Credits and license

The outline and openings follow Waveshare's published drawing and STEP file for the board, plus measurements of the stock shell.

© 2026 slickrick773. License: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Free to download, print and remix. Credit slickrick773 and share remixes under the same license. Not to be sold: not the files, the prints or remixes.

"Waveshare" only names the board this case fits. This is not a Waveshare product.
