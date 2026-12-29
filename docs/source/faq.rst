.. include:: /index.rst
   :start-after: start_hello_message
   :end-before: end_hello_message

FAQ
===

Sketch libraries
----------------

.. _install_update_lib_c:

Install or Update Sketch Libraries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you import a ``.zip`` file, App Lab may list the libraries the app needs under **Sketch Libraries**. They are installed automatically, so there is nothing to do.

Or, when you run the app, you may see an error like ``fatal error: xxxx.h: No such file or directory``.

You can install or update the missing library. Follow the two steps below.

#. Click **Add Sketch Library**.

   .. image:: /img/faq_add_lib_c.png

#. Search for the library named in the error message — for example, ``Arduino_HardwareServo``.

   .. image:: /img/faq_install_lib_c.png

Battery and charging
---------------------

What does the red reverse-polarity LED mean?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Power Pack is connected the wrong way round. Switch off, unplug it, turn the
keyed VH3.96-2P plug around (it only fits one way when seated correctly) or swap the
leads on the green screw terminal so that red is on **+** and black on **−**.

Why do the charge and battery-level LEDs blink?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The charger has no battery to charge. Check that the Power Pack is plugged into
the white **BAT** connector, then slide the **CHG OFF** switch to **–** to turn
the blinking indicators off, or back to **ON** after connecting a battery.

How do I read the battery level in code?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pin **A4** is the battery voltage divided by 3, so ``analogRead(A4) * 3`` gives
the battery voltage in millivolts, and pin **A5** is the charging status
(HIGH = charging, LOW = not charging). The two orange LEDs on the board also
show the level: two lit = high, one lit = medium, none lit = low.

What charger should I use?
~~~~~~~~~~~~~~~~~~~~~~~~~~

A standard 5V USB-C supply plugged into the Robot Shield's onboard USB-C port.
Do not exceed about 5.5V, and do not use the UNO Q's own USB-C port to charge
the pack — that port only powers the board and does not charge.
