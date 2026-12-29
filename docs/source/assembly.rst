.. include:: /index.rst
   :start-after: start_hello_message
   :end-before: end_hello_message

Assembly
========

Stack the Robot Shield on the Arduino UNO Q, plug in the Power Pack, and the
board stack is ready for the basic lessons. Nothing needs to be soldered.

**1. Stack the Robot Shield on the UNO Q**

#. Slide the Robot Shield's **POWER** switch to **OFF**.
#. Line up the Robot Shield headers with the UNO Q's top-side Arduino headers (D0–D13, A0–A5 and the power pins), then press the shield down firmly until every pin is fully seated.

   .. image:: /get_start/img/robot_shield.png
      :width: 500
      :align: center

#. Check that the shield sits level and no header pin is left outside its socket.

**2. Connect the Power Pack**

#. The Power Pack's white VH3.96-2P plug is keyed — it only fits the Robot Shield's white **BAT** connector one way. Line it up with the connector and push it all the way in.
#. If you are using a pack with bare leads instead, clamp the red lead into the green **BAT** screw terminal's **+** side and the black lead into the **−** side, then tighten both screws.

   .. image:: /img/battery_pack.png
      :width: 500
      :align: center

#. Double-check the polarity before switching on: red to + and black to −. A reversed pack will not damage the shield — it disconnects and lights the red reverse-polarity indicator — but the board will not run from the pack.

**3. Power on**

#. Slide the **POWER** switch to **ON**. The green power LED lights up.
#. Check the two orange battery-level LEDs: two lit means the pack is well charged, one lit means medium, and none lit means the pack is nearly empty.

**4. Charge the Power Pack**

#. Plug a 5V USB-C supply (do not exceed about 5.5V) into the Robot Shield's onboard USB-C port. The charger brings the pack to 8.4V at about 1.45A, and charging starts on its own.
#. The red charge LED lights while charging and goes off when the pack is full. The two orange LEDs show the battery level.
#. With no battery connected, the charge indicator and the battery-level indicators blink. Slide the **CHG OFF** switch to **–** to turn both off, or back to **ON** to bring them back.

.. note::

   The Power Pack is shipped partly charged. Charge it fully before leaving the
   board untethered for a long session, and charge it every few months if it is
   stored for a long time.

**Optional: pan-tilt kit, AVIO Carrier and camera**

The basic lessons were written for the SunFounder AI Starter Kit for Arduino UNO Q.
Lessons 08, 13 and 15 also use the **pan-tilt kit** with two servos, and the
multimedia, IoT and AI lessons use the **AVIO Carrier**, camera, microphone and
speaker. Those parts are not included in this kit. If you own the AI Starter Kit,
follow its assembly guide for mounting them:
`Assembly <https://docs.sunfounder.com/projects/unoq-ai-kit/en/latest/get_start/assembly.html>`_.

Once the board stack is assembled, start with the first basic lesson: :doc:`/basic/basic`.
