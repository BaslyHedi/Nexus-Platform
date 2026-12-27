# 2.3 - LD-1501MG steering servo · and the drive motors

Captured from the ThinkRobotics listing for the Hiwonder Ackerman metal chassis -
**ThinkRobotics** · *Ackerman metal chassis listing, motor and servo specs*. That document
is copyrighted and **not in the repository**; the numbers below are the whole of what it
gave us. Fetch it by hand if you need the original.

## LD-1501MG steering servo

| Parameter | Value |
|---|---|
| **Working voltage** | **6–8.4 V** - *not* a 5 V part |
| Stall torque | 13 kg·cm @ 6 V · 15 @ 6.5 V · **17 @ 7.4 V** |
| Speed | 0.16 s/60° @ 7.4 V |
| Rotation | 0–180°, 0.3° precision |
| Control | PWM, 500–2500 µs |
| Weight | 61 g |

**Design consequence:** this servo can never sit on a 5 V logic rail. It is fed either by
the Hiwonder driver's own BEC or by a dedicated 6–7.4 V supply. This is what makes the
two 5 V rails purely logic rails.

## Encoder gear motors (×2, rear axle)

| Parameter | Value |
|---|---|
| Rated voltage | 12 V |
| Rated power | ~7 W and 0.36 A per Hiwonder, which do not agree: 12 V x 0.36 A is 4.3 W, and 1.2 kg·cm at 280 rpm is 3.5 W at the shaft |
| Gear ratio | **1:30**, read off the sticker on the motors, 2026-12-27 (JGB37-520R30-12) |
| Speed | 320 rpm no-load · 280 rpm rated |
| Stall torque | 5.8 kg·cm; rated 1.2 kg·cm |
| Stall current | **3.2 A** per Hiwonder. HW-13 and the BOM's fuse plan count with 2.3 A |
| Shaft | 6 mm D-shaft |
| Encoder | AB dual-phase, 11 magnetic poles |
| Connector | PH2.0-6PIN |

### Which ratio is fitted, and the speed it gives

Read in Hiwonder's own pages on 2026-12-27. They do not agree with each other, and **the sticker decides: 1:30**. The
other numbers of the table above are Hiwonder's for that motor:

- **1:90, 110 rpm:** the product page of the kit (*Hiwonder Ackerman Intelligent Car*), the constant in the Arduino example, and
  `MOTOR_JGB520_TICKS_PER_CIRCLE 3960` in the STM32 example. The examples also limit the speed to about 0.3 m/s.
- **1:30:** the prose of the chassis wiki, which names the motor JGB37-520R30-12.

The product page of the kit is therefore wrong for this delivery, and so are the constants of the examples: **use 1320 encoder
counts per wheel turn, not 3960**. The series, from the *520 DC Gear Motor* page, with the speed calculated for the 75 mm wheel at 12 V:

| Motor | No-load | Rated | Vehicle speed, no-load / rated | Rated torque | Stall current |
|---|---|---|---|---|---|
| JGB37-520R90-12 | 110 rpm | 85 rpm | 0.43 / 0.33 m/s | 2.6 kg·cm | 3.2 A |
| JGB37-520R60-12 | 170 rpm | 146 rpm | 0.67 / 0.57 m/s | 1.9 kg·cm | 3.2 A |
| JGB37-520R30-12 | 320 rpm | 280 rpm | 1.26 / 1.10 m/s | 1.2 kg·cm | 3.2 A |
| JGB37-520R20-12 | 500 rpm | 390 rpm | 1.96 / 1.53 m/s | 1.0 kg·cm | 3.9 A |

**To confirm on the vehicle:** 1320 encoder counts for one wheel turn.
