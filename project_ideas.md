# ESP32 Starter Kit Project Ideas

These projects use only the capabilities documented for the ELEGOO Super Starter Kit ESP32-32 V1.0 (2026), including the ESP32's built-in Wi-Fi/Bluetooth and the components used by the supplied tutorials.

The rankings emphasize **practical electronics difficulty** - wiring, power distribution, pin conflicts, calibration, and mechanical setup - rather than Python difficulty. They assume a working MicroPython installation and strong Python programming skills.

For detailed hardware capabilities and tutorial pin assignments, see [ESP32_Starter_Kit_Capabilities.md](ESP32_Starter_Kit_Capabilities.md).

## Track A: Projects for someone with theoretical physics knowledge

These ideas use the kit as a small measurement, modelling, and control laboratory.

| Rank | Project | Main hardware | Interesting aspects and learning goals |
|---:|---|---|---|
| 1 | RGB status lamp | RGB LED, resistors | Learn PWM, polarity, and current limiting. Implement perceptually linear brightness, colour interpolation, or colour-temperature effects. |
| 2 | Reaction-time experiment | Button, OLED, buzzer | Run randomized trials with debounce, false-start detection, distributions, summary statistics, and uncertainty estimates. |
| 3 | Joystick-controlled synthesizer | Joystick, passive buzzer, OLED | Map two analog axes to pitch and duration or mode; explore musical scales, frequency ratios, and nonlinear mappings. |
| 4 | Tilt and motion alarm | Tilt switch or PIR, RGB LED, buzzer | Work with digital inputs, pull-ups, state machines, trigger filtering, arming delays, and false-positive rejection. |
| 5 | Environmental desk display | DHT11, OLED | Display temperature, humidity, dew point, heat index, rolling averages, and short-term trends. |
| 6 | Ultrasonic rangefinder | HC-SR04, OLED, buzzer | Measure time of flight, filter noisy observations, estimate uncertainty, calibrate systematic offsets, and provide audio feedback. |
| 7 | Electronic spirit level | GY/MPU-6500, OLED, RGB LED | Calibrate accelerometer offsets, transform coordinates, calculate tilt, and compare filtering methods. |
| 8 | RFID explorer | RC522, RFID cards/tags, OLED, buzzer | Learn SPI, inspect UIDs, maintain authorization lists, and examine RFID data organization. Begin with read-only operations. |
| 9 | Wi-Fi environmental dashboard | DHT11 or NTC, OLED, Wi-Fi | Serve a local browser dashboard with moving averages, extrema, alerts, and downloadable observations. |
| 10 | Temperature-corrected speed-of-sound experiment | HC-SR04, DHT11, OLED | Compare measured echo time with a temperature-dependent sound-speed model; separate timing noise, sensor bias, and environmental effects. |
| 11 | Servo light-seeking instrument | Servo, LDR, OLED | Sweep through angles, measure intensity, fit a response curve, locate its maximum, and point toward the strongest source. |
| 12 | Keypad combination lock | 4x4 keypad, OLED, servo, buzzer | Combine a dense input matrix, menus, stored credentials, lockouts, and actuator control. |
| 13 | Stepper instrument dial | Stepper, ULN2003, OLED or seven-segment display | Convert a measured quantity to angular position; investigate step sequencing, backlash, repeatability, and open-loop position assumptions. |
| 14 | Scanning ultrasonic radar | Servo or stepper, HC-SR04, OLED or Wi-Fi | Produce a polar distance map and explore beam width, specular reflection, multipath echoes, angular resolution, and averaging. |
| 15 | Multi-factor access station | RC522, keypad, OLED, servo or relay, PIR, buzzer, Wi-Fi | Require card and PIN, detect approach, operate a latch prototype, and maintain an event log. Pin allocation and power design become significant. |
| 16 | Closed-loop experimental platform | Motor, stepper, or servo; suitable sensors; OLED; joystick; Wi-Fi | Collect step responses, estimate simplified plant models, and compare control strategies. This requires the most careful mechanics, power, calibration, and failure handling. |

### Particularly strong physics-oriented projects

#### Temperature-corrected ultrasonic metrology

Measure echo time at a known distance while the DHT11 measures temperature. Compare the inferred sound speed with a simple model such as:

\[
c(T) \approx 331.3 + 0.606T\ \text{m/s}
\]

Extensions include repeated-measurement statistics, outlier rejection, calibration of fixed timing offsets, and comparing the effects of temperature uncertainty and timing noise.

#### Accelerometer inclinometer

Use the stationary acceleration vector to calculate pitch and roll. Calibrate offsets and scale factors, investigate noise and filtering delay, and demonstrate why accelerometer-only orientation becomes unreliable during translational acceleration.

#### Servo photogoniometer

Sweep the LDR across an angular range and record intensity versus angle. Locate the strongest direction, test simple response models, and compare raw readings with fitted or filtered results.

#### Ultrasonic polar scanner

Rotate the HC-SR04 using the servo or stepper and draw a polar map in a browser. Examine how target angle, surface orientation, range, and scan speed affect the result.

#### Closed-loop control laboratory

Use the joystick or potentiometer as a setpoint, an actuator as the plant, and an appropriate sensor as feedback. Log responses over Wi-Fi and compare different controller settings or algorithms.

### Recommended physics-track progression

1. Reaction-time experiment
2. Environmental desk display
3. Electronic spirit level
4. Temperature-corrected ultrasonic experiment
5. Servo light-seeking instrument
6. Scanning ultrasonic radar
7. Multi-factor access station or closed-loop platform

## Track B: Practical, daily-life, and fun projects

These ideas require no physics background. The focus is on useful tools, automation, and games.

| Rank | Project | Main components | Practical or fun result |
|---:|---|---|---|
| 1 | Custom notification light | RGB LED, resistors | Create colour patterns for busy/available status, timers, alerts, or decorative lighting. |
| 2 | Button doorbell or desk-call button | Button, active buzzer, RGB LED | Press the button to play a sound and flash a pattern. Add mute and acknowledgement modes. |
| 3 | Reaction-time game | Button, OLED, buzzer | Wait for a random cue, press quickly, and display reaction time, best score, and false starts. |
| 4 | Pomodoro and break timer | OLED, button or keypad, buzzer, RGB LED | Provide configurable work/break periods, visual status, pause/resume, quiet mode, and audible reminders. Wi-Fi can provide clock time. |
| 5 | Tilt-controlled digital dice | Tilt switch or IMU, OLED, buzzer | Shake or tilt the board to roll a die, choose a random activity, or select someone from a list. |
| 6 | Joystick OLED game | Joystick, OLED, buzzer | Build Snake, Pong, Breakout, a maze, or a menu-driven collection of small games. |
| 7 | Room comfort display | DHT11, OLED, RGB LED | Show temperature and humidity with colour-coded comfort states and daily minimum/maximum values. |
| 8 | Automatic night light | LDR, RGB LED or LED bank, potentiometer | Turn on gradually when the room becomes dark; use the potentiometer for sensitivity and a button for manual override. |
| 9 | Motion-triggered welcome light or alarm | PIR, RGB LED, buzzer, OLED | Display a welcome message when someone approaches, or activate an alarm after an arming delay. |
| 10 | Parking and shelf-distance assistant | HC-SR04, LED bank, buzzer | Increase LED and buzzer urgency as a car, box, or other object approaches a chosen stopping point. |
| 11 | IR remote utility | IR receiver, IR transmitter, OLED | Identify remote buttons and use them to control lights, timers, a servo, or a motor. An advanced version can replay supported commands. |
| 12 | Wi-Fi room dashboard | DHT11, LDR, PIR, OLED, Wi-Fi | View temperature, humidity, light, and recent motion from a phone browser without installing an application. |
| 13 | RFID check-in or habit tracker | RC522, RFID cards/tags, OLED, buzzer, Wi-Fi | Tap a card to record arrival, begin a work session, complete a daily habit, or select a user profile. |
| 14 | Temperature-controlled desktop fan | DHT11 or NTC, DC motor, L293D, OLED, potentiometer | Automatically vary fan speed with temperature while supporting manual speed and threshold controls. |
| 15 | Keypad-controlled tabletop lock | Keypad, servo, OLED, buzzer | Enter a PIN to move a servo between locked and unlocked positions. Add lockout delays, PIN changes, and an administrator mode. |
| 16 | Remote-controlled turntable or pointer | Stepper, ULN2003, IR receiver or joystick, OLED | Precisely rotate a small pointer or demonstration platform using a remote or joystick. |
| 17 | Scanning proximity monitor | Servo or stepper, ultrasonic sensor, OLED or Wi-Fi | Sweep the sensor and show where nearby objects are located; useful as a garage or doorway prototype. |
| 18 | Multi-factor locker or access station | RFID, keypad, OLED, servo or relay, PIR, buzzer, Wi-Fi | Require an authorized card and PIN, detect approach, operate a latch prototype, and expose an access log in a browser. |
| 19 | Personal desk automation hub | OLED, joystick or keypad, sensors, LEDs, buzzer, Wi-Fi | Combine timers, room conditions, reminders, games, motion alerts, and controls in one menu-driven system. |

### Particularly useful practical projects

#### Pomodoro and reminder station

Possible features include:

- configurable work and break durations;
- OLED countdown and RGB status indication;
- quiet and audible modes;
- clock synchronization over Wi-Fi;
- completed-session statistics;
- joystick or keypad configuration menus.

#### Room comfort dashboard

Display temperature, humidity, light level, and recent motion. The ESP32 can provide a mobile-friendly local webpage while the OLED shows an always-visible summary.

#### Automatic night light

Use the LDR to estimate ambient brightness and fade an LED smoothly. Let the potentiometer control the activation threshold, and add hysteresis so the light does not flicker near that threshold.

#### RFID habit tracker

Assign each card or tag to an activity such as exercise, medication, study, arrival, or departure. Tapping a tag records the event and confirms it on the OLED. A local Wi-Fi page can show recent activity.

#### Parking-distance assistant

Display distance on the OLED, represent proximity with the LED bank, and make the buzzer increasingly urgent near the selected stopping point. Use the keypad or joystick to configure warning distances.

#### Temperature-controlled fan

Support automatic speed based on temperature and manual speed using the potentiometer. Display the current temperature and requested speed, and enforce a minimum starting speed to reduce motor stalling.

#### Desk automation hub

A joystick-driven OLED menu could include:

- clock and Pomodoro timer;
- room conditions;
- night-light controls;
- motion history;
- RFID habit check-in;
- reaction and joystick games;
- IR remote control;
- motor or servo controls;
- Wi-Fi settings and browser dashboard.

Build and test every feature as an independent MicroPython module before integration.

### Recommended practical-track progression

1. Notification light
2. Reaction-time game
3. Pomodoro timer
4. Room comfort display
5. Automatic night light
6. Parking assistant
7. Joystick OLED game
8. Wi-Fi room dashboard
9. RFID habit tracker
10. Temperature-controlled fan
11. Keypad lock
12. Multi-factor access station or desk automation hub

## Shared practical boundaries

- ESP32 GPIO signals are 3.3 V only. Do not feed a 5 V signal directly into a GPIO.
- Protect the ESP32 from a 5 V HC-SR04 Echo signal with appropriate level reduction.
- Use a series resistor for every LED channel.
- Do not power motors, relay coils, or heavily loaded servos from a GPIO.
- Use the L293D for the DC motor and the ULN2003 board for the stepper.
- Give actuators an appropriate low-voltage supply and connect its ground to ESP32 ground.
- Use the relay only for safe low-voltage loads while learning; do not connect mains voltage.
- Test each module separately before combining circuits.
- Write down a complete pin map before wiring a multi-module project. The supplied examples frequently reuse GPIO5, GPIO18, GPIO19, GPIO21, and GPIO22.
- When Wi-Fi and analog sensing are used together, GPIO34 and GPIO35 are convenient ADC1 input-only pins.
- Begin RFID experiments with read-only operations. Some example operations can permanently alter compatible cards.
- Motorized projects may need a simple mechanical support or enclosure even though the electronic prototype uses only kit capabilities.
