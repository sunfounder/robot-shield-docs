.. include:: /index.rst
   :start-after: start_hello_message
   :end-before: end_hello_message

Hardware Introduction
=====================

This page describes the two parts in the box: the **Robot Shield** expansion board
and the **Power Pack** battery. The shield is where every wire goes; the Power
Pack is what keeps the board stack running when the USB cable is unplugged.

.. _cpn_robot_shield:

Robot Shield
------------

.. image:: /get_start/img/robot_shield.png
   :width: 500
   :align: center

The **Robot Shield** is the expansion board that turns the Arduino UNO Q into a complete robotics controller. It stacks directly onto the UNO Q headers and adds two motor channels, a full power and battery-charging system, and a set of labelled 3-pin headers for servos, sensors, and breadboard circuits.

Almost every hands-on lesson in the basic module is powered through the Robot Shield: the board brings out the UNO Q's digital, PWM, and analog pins, supplies 5V and 3.3V to the breadboard rails, and keeps the electronics running from either USB-C or the Power Pack battery.

**Specifications**

* **Compatible board** — Arduino UNO Q, a stack-on expansion board that is **not included** with this kit.
* **Battery** — 7.4V (2S) Li-Polymer Power Pack, 2000mAh, **included** with this kit; a bare 7.4V (2S) pack can also be used.
* **System voltage** — 5V, from the battery step-down or a direct USB supply.
* **USB-C (onboard)** — Power and charging, 5V input that must not exceed about 5.5V; the data pins are unused.
* **USB-C (via UNO Q)** — Power only, no charging.
* **Battery connector** — A KF350 2P screw terminal and a VH3.96 2P plug-in connector.
* **Motor drive** — 2 channels at 5V, about 1.8A each, H-bridge with forward/reverse and PWM.
* **Motor connector** — 2 x XH2.54 2P, upright.
* **IO logic level** — 3.3V.
* **Indicators** — Power (green), charging (red), reverse polarity (red), and battery level (orange x2).
* **Power switch** — Slide switch with a dual-PMOS hard cutoff.

.. note::

   The Robot Shield has no processor of its own. Every pin is wired straight through to the UNO Q, so all of the control logic is written in your sketches on the UNO Q.

**Interfaces**

* **Battery input** — The VH3.96 2P plug-in connector and KF350 screw terminal take a 7.4V (2S) lithium battery; the Power Pack in this kit plugs straight into the white connector.
* **Onboard Type-C** — Power and charging; if no battery is connected, the charge indicator blinks to show that charging is unavailable.
* **Power switch** — Slide the switch to ON to power the board, or OFF to cut the whole board with no leakage.
* **Motor outputs x2** — XH2.54 2P connectors for two DC motors (MOTOR0 and MOTOR1).
* **Digital / PWM headers** — 2.54 mm headers carrying the UNO Q digital IO; the pins are **3.3 V logic** and most of them tolerate 5 V *as inputs*, so a 5 V sensor module can drive them — see **Voltage limits** below for the pins that cannot.
* **Analog / sensor headers** — A0–A3 at 3.3V for sensors; A4 and A5 are used internally for battery status.
* **Status pins** — A4 reads the battery voltage divided by 3, and A5 reports the charging status.

**Pin Headers**

.. image:: /get_start/img/shield_io_headers.png
   :width: 600
   :align: center

The digital / PWM header carries the UNO Q pins and is best used for outputs such as PWM speed control, motor and servo signals, and digital outputs.

* **D0–D13** — digital IO (D0 = RX, D1 = TX). ``analogWrite()`` PWM works on every one of them except **D4**; the documented PWM pins are **D3, D5, D6, D9, D10, and D11**.
* **20 (SDA) and 21 (SCL)** — I²C data and clock.

.. note::

   **D2/D3 (Motor 0) and D5/D6 (Motor 1) are wired to the H-bridge driver inputs.**
   The driver holds those pins LOW even when the pin is set to ``INPUT_PULLUP``, so
   a button or sensor wired to one of them never reads HIGH. Use them as outputs
   only — for buttons and sensors, use **D4**, **D7–D13**, or **A0–A3**.
   D4 has no hardware PWM, so ``analogWrite()`` only switches it on or off,
   but ``tone()`` works on any digital pin.

The analog / sensor header runs at 3.3V and is the right place to connect sensors.

* **A0–A3** — analog sensor inputs.
* **A4 and A5** — not broken out to a header. Internally, A4 is the battery voltage divided by 3 (multiply by 3 to get the battery voltage) and A5 is the charging status (HIGH = charging, LOW = not charging).

**Voltage limits**

Two pins are tighter than the rest and must always be checked before you connect anything:

* **A0 and A1** are wired straight to the STM32 ADC. They must never see 5 V: the absolute maximum is VDD + 0.3 V, about **3.6 V**.
* **~D3 (PB0)** has a TT-type I/O structure and tolerates only **3.6 V in every mode**, digital output included.

**Motor Outputs**

.. image:: /get_start/img/shield_motor_ports.png
   :width: 600
   :align: center

The Robot Shield drives two DC motors through H-bridge chips. Each output is controlled by a pair of UNO Q pins.

* **MOTOR0** — controlled by D2 / D3.
* **MOTOR1** — controlled by D5 / D6.

The H-bridge responds to the two pins like this.

* **HIGH / LOW** — Forward, with the speed set by the PWM duty cycle.
* **LOW / HIGH** — Reverse, with the speed set by the PWM duty cycle.
* **LOW / LOW** — Coast; the outputs are high-impedance and the motor free-wheels.
* **HIGH / HIGH** — Brake; the motor terminals are shorted and the motor stops.

Each motor channel is protected by a self-resetting fuse (1A hold / 2A trip), and the 5V rail by a 4A / 8A self-resetting fuse.

**Power and Charging**

.. image:: /get_start/img/shield_pwr.png
   :width: 600
   :align: center

The photo above marks the three battery parts:

* **Charge switch** — the **CHG OFF** switch, which turns the two charging indicators on and off (see **The Charge Switch** below).
* **Battery terminal** — the green screw terminal; clamp bare battery leads here.
* **Battery connector** — the white plug-in connector; the Power Pack in this kit comes with the matching VH3.96-2P plug.

You can connect up to three power sources at the same time. The board uses ideal-diode ORing to automatically pick the highest one, with almost no voltage drop and no reverse current between sources.

* **Power Pack (7.4V 2S)** — plugs into the battery connector or terminal, and supplies the whole board through the 5V step-down when external power is removed.
* **Onboard USB-C** — the preferred 5V input for both power and charging; plug it in to run the board and charge the battery.
* **Arduino UNO Q USB-C** — connects through a Schottky diode with a slight voltage drop, so it is best for computer power and communication.

**Charging**

Plug a standard 5V supply (do not exceed about 5.5V) into the onboard USB-C. The onboard charger brings the pack to a constant 8.4V at roughly 1.45A, and charging is protected against under-voltage, over-voltage, and over-temperature. A reversed battery will not damage the board — it simply disconnects and lights the red reverse-polarity indicator.

**When to use the battery**

The battery is optional for low-current projects: sensors, LEDs, and the onboard matrix all run from USB-C alone. For servos and motors, connect the battery or an external 5V supply to the onboard USB-C — the UNO Q's own USB-C is not meant for that current.

**Good to know**

* All three sources can be connected at once. Below about 15W the external input powers the system directly and can top up the battery at the same time.
* With no battery and only the onboard USB-C connected, the charge and battery-level indicators blink — see **The Charge Switch** below.
* The UNO Q's USB-C also handles upload and serial communication, but its Schottky drop makes it a poor choice for high-current loads such as servos and motors.

**Indicators**

* **Green** — 5V power ready.
* **Red** — Charging.
* **Red** — Battery connected in reverse, lit only when the pack is reversed.
* **Orange x2** — Battery level: two lit = high, one lit = medium, none lit = low (charge soon).

**The Charge Switch**

The **CHG OFF** switch on the left edge of the board controls the two charging indicators. It has two positions: **ON** (indicators on) and **–** (indicators off).

* **With a battery connected** — plug a USB-C cable into the Robot Shield's onboard USB-C. Charging starts on its own, and both the charge indicator and the battery-level indicators light up.
* **With no battery connected** — the charger has nothing to charge, so the charge indicator and the battery-level indicators blink. Slide the **CHG OFF** switch to **–** to switch both indicators off, and slide it back to **ON** to bring them back.

.. _power_pack:

Power Pack
----------

.. image:: /img/battery_pack.png
   :width: 500
   :align: center

The **Power Pack** (model SFB20002S3C) is a 7.4V (2S) Li-Polymer battery made of two 103450 cells in series, with a protection board built into the pack. Its keyed VH3.96-2P plug fits the white battery connector on the Robot Shield, so there is nothing to wire up.

**Specifications**

* **Model** — SFB20002S3C.
* **Battery type** — Li-Polymer (Li-Po).
* **Cell configuration** — 103450 Li-Polymer × 2 (2S1P).
* **Nominal voltage** — 7.4V (2S).
* **Nominal capacity** — 2000mAh at 0.2C discharge.
* **Rated energy** — 14.8Wh.
* **Charge cut-off voltage** — 8.4V (4.2V per cell).
* **Discharge cut-off voltage** — 6.0V (3.0V per cell).
* **Standard charge current** — 0.2C, about 6 hours.
* **Maximum charge current** — 1.0C, at a charge temperature of 10–45°C.
* **Maximum discharge current** — 3.0C, at a discharge temperature of −10–55°C.
* **Cycle life** — ≥300 cycles to 80% of initial capacity.
* **Connector and lead** — VH3.96-2P, 15cm red/black silicone wire, 18AWG.
* **Dimensions and weight** — approx. 34 × 53 × 19.6 mm (2S module) and approx. 69.4 g.
* **Operating temperature** — −10°C to +80°C.

**Protection**

The pack has its own protection board (protection IC 2120XB with HF8810A MOSFETs) that guards against over-charge, over-discharge, over-current and short-circuit, and supports charging from 0V. The board's maximum continuous charge/discharge current is 8.0A — well above what one Robot Shield draws, which is why the 18AWG lead is kept thick.

.. image:: /img/battery_pack_back.png
   :width: 500
   :align: center

**Safety**

* Do not disassemble, puncture or short-circuit the pack — the warnings are printed on the back of the case.
* Charge the pack only through the Robot Shield's onboard USB-C port (5V, do not exceed about 5.5V) or with a proper 2S lithium charger.
* Charge at 10–45°C, and keep the pack away from water and heat.
* If the pack gets hot, swells, or the case is damaged, stop using it.

To attach the pack to the board, see :doc:`assembly`.
