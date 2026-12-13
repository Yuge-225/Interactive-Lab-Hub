# D-Light: A Sunflower Powered by Your Sunlight

**Course:** Interactive Device Design — Fall 2026

**Team:** Jiesen Huang, Serena Tsai, Yuge Xu, Youzhu Jin, Zijii Zhang, and Terence Zhang

**Project Description:** D-Light is a health-tech companion for daylight and vitamin D. A wearable badge measures the light and UV a person actually gets during the day. An expressive robotic sunflower turns that data into behaviour you can see. A personal vitamin D model, a joystick health station and a Health dashboard then explain what that light means for this person's body. The model accounts for skin colour, age, diet and supplements, and the project treats skin colour as a health-equity question: the same sun gives different people very different amounts of vitamin D. D-Light estimates and encourages; it does not diagnose.

---

## 1. Project Selection: Topic, Motivation, and User Experience

### 1.1 The Big Idea

D-Light is a sunflower that lives on your desk and "eats" the sunlight you collect each day.

During the day, the user wears a small badge that measures light and UV exposure. When the user returns home and docks the badge, the sunflower responds to the collected data through physical movement, facial expressions, and feedback.

The sunflower sways its head with larger, more energetic movements when the user has collected sufficient sunlight, while its movements become smaller and gentler—or stop entirely—when sunlight exposure is low.

By taking care of the sunflower, users are encouraged to become more mindful of their own daily routines.

The same light data also feeds a personal health model. A second Raspberry Pi next to the flower works as a small **vitamin D health station**: with a joystick, the user sets up a health profile, confirms today's sun, logs a supplement and vitamin D foods, and sees how close they are to their daily need. The web dashboard's **Health** tab shows the full picture, from a skin-colour comparison and a breakdown of risk factors to the vitamin D season in New York and a printable summary to take to a doctor. The flower makes the habit feel personal; the health station and the dashboard make it measurable.

### 1.2 Motivation

During winter, shorter daylight hours and indoor lifestyles can reduce people's opportunities for natural light exposure.

Light exposure plays an important role in regulating circadian rhythms, sleep, and overall well-being. However, people often have limited awareness of how much natural light they encounter throughout the day.

Sunlight matters for two health reasons:

- **Vitamin D.** The skin makes vitamin D when UVB light reaches it. Vitamin D keeps bones and muscles healthy, and many people do not get enough, especially in winter. In New York the noon sun stays below about 45° from roughly October to February. At that angle the atmosphere filters out most UVB, so the skin makes almost no vitamin D even on a clear day ("vitamin D winter"). Food and supplements have to fill the gap.
- **The body clock.** Bright daylight, especially in the morning, sets the circadian rhythm, which affects sleep, alertness and mood. Indoors, light is usually a few hundred lux; outdoors, even on a cloudy day, it is thousands.

**Same sun, different skin.** Melanin protects the skin from UV, but it also slows how fast the skin makes vitamin D. In our model, a person with very dark skin needs about five times as long in the same sun as a person with very fair skin to make the same amount. Vitamin D deficiency is more common among people with darker skin, yet most sun advice ("15 minutes a day is enough") assumes fair skin. We wanted a device whose advice changes with the person instead of giving everyone the same rule.

Most tracking tools present health-related data through charts, numbers, and notifications. D-Light explores a different approach by making environmental data visible through the behavior of a physical companion, and then backing that feeling with a transparent, personal health estimate for anyone who wants the numbers.

**Design Question:**

How might we turn daily sunlight exposure into a playful, emotionally engaging interaction that encourages people to reflect on their well-being, and help each person understand what that light means for their own body, whatever their skin colour, age or diet?

### 1.3 Target Users

Our primary target users include:

- Students who spend long hours studying indoors.
- Office workers with limited opportunities for outdoor activities.
- People experiencing shorter daylight hours during winter.
- Individuals interested in playful approaches to everyday wellness awareness.
- People with darker skin, who need more sun for the same vitamin D and are poorly served by one-size-fits-all sun advice.
- Groups with a higher risk of low vitamin D: adults over 70, people on vegan diets, and people with conditions that reduce absorption.
- Anyone who wants concrete data (a week of light, food and supplements) to bring to a conversation with their doctor.

### 1.4 User Experience

### Morning — Greeting and Preparation

When the user approaches D-Light in the morning, the sunflower detects their presence and turns toward them. Through its built-in microphone and speaker, D-Light greets the user and reads a short morning brief: the weather, the best time to be outside for light and vitamin D, and today's goal in minutes of bright light. The brief ends by reminding the user that they can double-click the knob to talk to the flower.

Before leaving, the user puts on the wearable sunlight badge to begin collecting their daily light exposure.

### Daytime — Collecting Sunlight

Throughout the day, the user wears the badge during their normal activities. The badge periodically measures ambient light and UV exposure without requiring the user to interact with it.

The collected data represents the user's daily light exposure and will later determine how the sunflower responds.

### Returning Home — Feeding the Sunflower

When the user returns home, they connect the badge to D-Light through its magnetic USB-C docking connection, transferring the collected sunlight data to the Raspberry Pi.

The sunflower responds through movements that reflect the user's sunlight exposure:

Sufficient sunlight: The sunflower sways its head with large, lively movements.
Moderate sunlight: The sunflower moves with smaller, gentle motions.
Low sunlight: The sunflower barely moves or remains still.

This interaction allows users to understand their daily sunlight exposure through the sunflower's physical behavior rather than relying solely on numerical measurements.

Next to the flower, the user can then do a one-minute **vitamin D check-in** on the health station (the second Raspberry Pi, with a joystick and a small screen):

1. **Sun.** The station fetches today's sun from the badge and shows how much vitamin D it gave this user's skin. While the badge is streaming, a live light strip updates every second.
2. **Supplement.** Did you take your vitamin D pill today?
3. **Food.** A carousel of drawn food pictures (salmon, trout, UV mushrooms, fortified milk and more); the joystick adds a serving.
4. **Result.** An animated ring shows today's total against the daily need, split into sun, food and supplement.

The first time, the station asks eight profile questions (skin colour, how much skin the sun reaches, age, sunscreen, diet, BMI, conditions that affect absorption, usual supplement). A double-click on the home screen reopens the profile at any time.

The web dashboard's **Health** tab follows the same order in six steps: (1) your profile, (2) same sun, different skin, (3) today and this week, (4) your risk, (5) the season, and (6) for your doctor.

### Conversational Interaction — Talking to D-Light

Users can speak directly to the sunflower through a microphone and receive AI-generated voice responses through its speaker.

D-Light uses the user's sunlight exposure data as context to provide relevant feedback and respond to questions. For example:

User: "How much sunlight did I get today?"
D-Light: "You spent quite a bit of time in bright light today! Look how happy I am!"

The sunflower can also respond to casual conversations, allowing the interaction to feel less like checking a health dashboard and more like communicating with a companion.

Short-term Conversational Memory

During an active conversation, D-Light remembers recent exchanges so users can ask follow-up questions without repeating themselves.

For example:
User: "I'm feeling tired today."
D-Light: "Sounds like a long day! Would you like to hear how much sunlight you collected?"
User: "Sure, tell me."
D-Light: "You spent relatively little time in bright light today. Maybe a short outdoor break tomorrow could be refreshing!"

D-Light retains conversation context only during the active interaction session. Once the session ends, the conversation context is cleared rather than stored as a permanent personal memory.

Sunlight measurements may be retained separately for the device's data-processing needs, but personal conversations are not saved for future sessions.

Interaction Goal

By combining passive sunlight sensing, expressive physical movements, and contextual voice conversations, D-Light aims to make sunlight awareness more approachable, engaging, and emotionally meaningful.

D-Light is intended to support everyday awareness and reflection. It does not diagnose medical conditions or directly measure vitamin D levels. Only a blood test of 25-hydroxyvitamin D, 25(OH)D, measures vitamin D status. That is why the Health tab ends with a printable summary for a doctor: the week of light, food and supplements, the user's risk factors, the NIH reference ranges for the blood test, and questions to ask.

**Health data and ethics.** The profile, food log and light data are stored only on the team's own Raspberry Pis; there are no accounts and no cloud database. When the user talks to the flower, only the spoken question and a short summary of the day go to the language model that writes the reply. Conversations are not stored after a session ends. Every estimate shows the inputs it used and links back to public sources (the NIH Office of Dietary Supplements), and the risk breakdown explains each point instead of giving an unexplained score. Skin colour is asked in plain words ("Very fair" to "Very dark"), because it changes the advice, not to label the user.

### 1.5 Project Planning

Our project consists of three interconnected systems:

1. **Light Badge:** Wearable sensing, data logging, and synchronization.
2. **Sunflower & Raspberry Pi:** Physical construction, servo movement, proximity sensing, and hardware control.
3. **System Interaction:** Light-data interpretation, communication, mood input, and user-facing feedback.
4. **Health Model and Health Station:** the personal vitamin D model, the joystick check-in on the second Pi, and the Health dashboard.

| Period | Goal |
|---|---|
| Nov 11–16 | Finalize design, materials, and initial technical approach |
| Nov 17–23 | Develop and test individual subsystems |
| Nov 24–30 | Integrate subsystems and prepare the core interaction loop |
| Week of Dec 1 | Functional check-off |
| Dec 1–7 | User testing, iteration, and final demonstration |
| Dec 9–12 | Vitamin D health model, health station check-in, and Health dashboard |
| Dec 14 | Final documentation and deliverables |

Potential risks include sensor availability, data transfer failures and unreliable proximity tracking. The fallback approach prioritizes demonstrating the core sunlight-data-to-sunflower-response interaction using simulated data where necessary.

---

## 2. Exploration of Ideas

### 2.1 Initial Brainstorming: Health & Well-being

Our project began with a collaborative brainstorming discussion among our team members. We were initially interested in developing an interactive device related to health and well-being, particularly focusing on everyday health factors that people may overlook or find difficult to monitor.

We also wanted to explore an alternative to conventional health-tracking products. While many existing solutions rely on numerical measurements, dashboards, or mobile notifications, we were interested in making health awareness more tangible, playful, and interactive.

Our initial design direction centered on two questions:
- How might we help people become more aware of health-related factors they often overlook in their daily lives?
- How might we transform passive health monitoring into a more engaging physical interaction?

We also agreed early that whatever we built should give advice that fits the individual. Health devices often assume an "average" user, and we wanted to avoid building one more tool that works best for the people who need it least.

### 2.2 Concept Exploration

We explored six possible directions, each addressing an aspect of everyday well-being that people may overlook or monitor only through conventional numerical interfaces.

#### Concept A — D-Light: Sunlight Awareness Companion

**Health Focus:** Daily sunlight exposure

D-Light transforms daily light exposure into an expressive physical interaction. Users wear a light-sensing badge throughout the day, and a robotic sunflower responds to the collected sunlight data through different swaying amplitudes.

The concept also incorporates AI-powered voice interaction, allowing users to ask questions about their sunlight exposure and engage in short conversations with the sunflower.

**Key Interaction:** Sunlight exposure → Wearable sensing → Sunflower movement and conversation

#### Concept B — Breathe Buddy: Breathing Awareness Companion

**Health Focus:** Breathing patterns and relaxation

Breathe Buddy uses a breathing sensor to detect the user's breathing rhythm and translates it into synchronized light patterns.

A desk lamp gently brightens and dims with each breath, helping users become more aware of their breathing patterns. It can also guide short breathing exercises through visual feedback.

**Key Interaction:** Breathing rhythm → Sensor input → Synchronized ambient lighting

#### Concept C — Posture Pal: Posture Awareness Robot

**Health Focus:** Sitting posture and prolonged inactivity

Posture Pal is a desktop robot that detects and mirrors the user's posture.

When the user remains hunched over for an extended period, the robot gradually bends forward to reflect their posture, providing a playful reminder to stretch or change position.

**Key Interaction:** Posture detection → Motion interpretation → Robotic movement

#### Concept D — Aqua Bloom: Hydration Companion

**Health Focus:** Daily hydration habits

Aqua Bloom is an interactive flower that responds to the user's water consumption.

A weight sensor placed beneath a drinking cup measures changes in water volume. As the user drinks water throughout the day, the flower gradually opens its petals or becomes more animated.

**Key Interaction:** Water consumption → Weight sensing → Flower blooming

#### Concept E — Sleep Sprout: Sleep Routine Companion

**Health Focus:** Sleep consistency and bedtime routines

Sleep Sprout is a small interactive plant designed to make bedtime routines more visible and engaging.

Using a user-controlled bedtime check-in and ambient light sensing, the device responds to the user's nighttime habits. When the user begins winding down, the plant slowly closes its petals and emits a soft glow. If the user continues using bright lights late at night, the plant remains awake.

Rather than attempting to diagnose sleep quality, Sleep Sprout encourages awareness of bedtime routines and nighttime light exposure.

**Key Interaction:** Bedtime routine and ambient lighting → Sensor input → Plant movement and gentle lighting

#### Concept F — Air Buddy: Indoor Air Quality Companion

**Health Focus:** Indoor air quality and ventilation awareness

Air Buddy is a small desktop companion that responds to changes in indoor air quality.

Using a CO₂ sensor, the device monitors ventilation-related changes in the surrounding environment. As CO₂ levels rise, the companion becomes less animated or changes its facial expression, encouraging users to consider improving ventilation.

When levels decrease, the companion becomes more energetic again.

**Key Interaction:** Indoor CO₂ measurements → Environmental sensing → Expressive feedback

### 2.3 Concept Selection

Among the six concepts, we preferred D-Light because it offered the strongest combination of meaningful health awareness, engaging physical interaction, and technical creativity. While concepts such as Breathe Buddy, Posture Pal, and Aqua Bloom addressed important everyday wellness habits, we felt that sunlight exposure was particularly interesting because it is something people rarely monitor consciously, especially during winter or when spending long hours indoors. Unlike hydration or posture, which people may already track through existing apps and wearable devices, daily light exposure is often overlooked despite its relevance to sleep, circadian rhythms, and overall well-being.

What made D-Light especially appealing was the natural connection between sunlight and a sunflower. Rather than simply displaying measurements or sending reminders, the device translates the user's daily sunlight exposure into expressive physical movements. When the user collects sufficient sunlight, the sunflower sways energetically; when exposure is low, its movement becomes subtle or stops entirely. This creates an intuitive and emotionally engaging interaction in which users feel as though they are caring for the sunflower while becoming more aware of their own habits.

We also saw greater opportunities for technical exploration and interaction design in D-Light. The combination of a wearable sensing badge, Raspberry Pi, servo-controlled movements, and AI-powered voice conversations allows us to explore multiple forms of human-device interaction within one cohesive system. Compared with the other concepts, D-Light offers a richer experience that extends beyond monitoring a single behavior, transforming environmental data into the personality and behavior of a physical companion.

Sunlight also had the clearest path to real health meaning. Light exposure links directly to two well-studied outcomes, vitamin D and the body clock, and both can be estimated from what a small light and UV sensor measures. It also raised a health-equity question the other concepts did not: the same daylight affects people differently depending on skin colour, age and diet. That gave us a reason to make the device personal rather than generic.

### 2.4 Original Sketches

![D-Light Concept Sketch](images/dlight-concept-sketch.png)

---

## 3. Documentation of Idea Development

This section documents how D-Light developed from an initial concept into a working prototype. After selecting D-Light as our project direction, we began building and testing the core technical components needed to connect sunlight sensing with physical sunflower behavior.

### 3.1 User Journey and Intended Interaction

We designed D-Light as a system that connects daily sunlight exposure with a tangible and expressive interaction.

The intended interaction flow is:

1. The user wears a sunlight-sensing badge during the day.
2. The badge collects light and UV-related data.
3. When the user returns home, the data is transferred to the D-Light system.
4. The sunflower responds through physical movement and facial expression.
5. The user can also interact with the sunflower through voice-based conversation.
6. The user checks in at the vitamin D health station: today's sun, a supplement, and foods.
7. The Health dashboard combines it all into a daily and weekly picture, a risk breakdown and a summary for a doctor.

This interaction flow guided the development of both the hardware and the user experience.
#### Storyboard 1 — Morning & Preparation
![D-Light Morning and Preparation](images/storyboard-01-morning.png)

#### Storyboard 2 — Daytime Sensing & Activities
![D-Light Daytime Sensing and Activities](images/storyboard-02-daytime.png)

#### Storyboard 3 — Docking, Feedback & Voice Interaction
![D-Light Docking, Feedback and Voice Interaction](images/storyboard-03-evening.png)

### 3.2 Early Prototyping and Technical Testing

After defining the overall concept, we began testing the core technical components required for D-Light.

Our first step was to verify whether a Raspberry Pi could successfully control the sensor and servo components that would later be used in the final sunflower system.

We successfully tested:

- Raspberry Pi connection and control
- Sensor input
- Servo actuation
- Communication between the Raspberry Pi and external components

This initial technical test confirmed that the core interaction loop—sensor input leading to physical movement—was feasible.
![Raspberry Pi sensor and servo test](images/pi-sensor-servo-test.png)

Before the final sunflower body was fully assembled, we also used substitute materials and simple props to simulate the sunflower and test the connection between movement and physical form. This allowed us to evaluate how the servo-driven motion might translate into sunflower behavior before completing the final build.
![Sunflower motion simulation 1](images/sunflower-simulation-01.png)
![Sunflower motion simulation 2](images/sunflower-simulation-02.png)

### 3.3 Physical Development of the Sunflower

In parallel with the technical testing, we also began constructing the physical sunflower.

This stage focused on exploring the flower’s appearance, structure, and assembly. We documented the process of building the sunflower body and considering how the servo-driven movement could be integrated into the final form.

The sunflower serves as the main expressive output of the system, so its physical construction is an important part of the design process rather than a purely decorative element.

The physical build process also helped us consider practical questions such as:

- how the flower head should move
- where the actuator should be placed
- how stable the structure needs to be
- and how the expressive behavior would be perceived by users

![Sunflower assembly](images/sunflower-assembly.png)

### 3.4 Wearable Badge Development

Alongside the sunflower's physical development, we also began developing the wearable badge responsible for collecting daily sunlight exposure data. This component was designed to operate independently while the user moves between indoor and outdoor environments.

#### Hardware Design and Setup

We selected the Adafruit ESP32-S3 Reverse TFT Feather as the main microcontroller, paired with an LTR390 sensor for light and UV measurements and a 350 mAh rechargeable LiPo battery. Measuring both was a health decision: visible light (lux) tells us about the body clock, and UV tells us about vitamin D, so one sensor covers both health signals.

During early development, we revised our original wireless communication concept and adopted magnetic USB-C docking as the intended method for transferring data to the Raspberry Pi and recharging the badge.

This decision reduced communication complexity while preserving the core interaction of collecting sunlight data during the day and transferring it to the sunflower when the user returns home.

#### Initial Sensor Testing

After updating the board's bootloader and installing CircuitPython 10.3.2, we verified communication with the LTR390 light sensor and the battery gauge.

The LTR390 was successfully detected at I2C address `0x53`, while the battery gauge responded at `0x36`.

During indoor testing, the badge recorded illuminance values of approximately 130–490 lux. The readings decreased when the sensor was covered, confirming that the sensor responded to changes in its lighting environment.

#### Debugging and Refinement

One challenge occurred when alternating between the LTR390's light and UV measurement modes. The first reading after switching modes sometimes returned zero.

To address this issue, we introduced a 0.25-second settling delay before taking the next measurement.

This refinement improved the reliability of the sensor-reading process and highlighted the importance of validating hardware behavior before integrating the data into the sunflower's responses.

#### Data Format and Integration Preparation

To enable parallel development, we also defined a JSON Lines (JSONL) data format for transferring badge measurements to the Raspberry Pi.

The proposed data structure includes docking information, individual light and UV samples, and indicators for missing measurements.

A Python-based synthetic data generator was developed to simulate sunny, overcast, and indoor scenarios. This allows other system components to be developed and tested without depending on the completion of the full badge firmware.

The initial sensor tests and data specification were the foundation for the next stage of development. On-device logging and docking to the Raspberry Pi were then built: the badge logs one record a minute, and a bridge on the Pi uploads the records when the badge is docked (see [`code/badge/firmware/`](code/badge/firmware/README.md) and [`code/badge/dock/`](code/badge/dock/README.md)). A demo mode lets visitors choose a sunny or a dark day with the badge's buttons, without waiting for a real day of sunlight ([`DEMO.md`](code/badge/dock/demo/DEMO.md)).

#### Enclosure

The badge case and the cradle that holds the magnetic cable on the flower pot come from one parametric model, so the cable head and the badge's opening line up by construction ([`code/badge/enclosure/`](code/badge/enclosure/README.md)). The printed badge, with the flower-shaped lid, appears in the [final video](#8-final-design) from 1:58.

![D-Light badge in its 3D-printed enclosure, connected to the dock by a USB-C cable](images/badge-docked.jpg)

*The assembled badge: a 3D-printed enclosure with a sunflower-petal lid, the Reverse TFT display with its three buttons, the LTR390 light sensor window, and the magnetic USB-C dock connector.*

![Badge enclosure model as worn, with the plain lid and the flower lid](code/badge/enclosure/out/badge_worn.png)

**Development References:**

- [Badge Design and Bring-Up Log](code/badge/README.md)
- [Sensor Testing Firmware](code/badge/firmware/bringup_test.py)
- [Badge Data Format](code/badge/data-format.md)
- [Synthetic Data Generator](code/badge/tools/fake_badge_data.py)

---

## 4. Functional Interaction

The intended core interaction of D-Light is:

**Light exposure → Badge records data → Data transfer → Raspberry Pi interprets exposure → Sunflower responds → Personal vitamin D estimate on the health station and the Health dashboard**

### 4.1 Functional Interaction Goals

The complete system should demonstrate the following interactions:

| User Action or Input | Expected System Response |
|---|---|
| User collects light exposure during the day | Badge records light and UV measurements |
| User docks the badge | Raspberry Pi receives recorded exposure data |
| Recorded sunlight exposure is low | Sunflower droops and presents feedback |
| Recorded sunlight exposure is sufficient | Sunflower lifts its head and displays a positive expression |
| UV exposure indicates a need for caution | Device displays a sun-protection reminder |
| User turns and confirms the mood knob | Mood is recorded and the device presents a response |
| User approaches the sunflower | Proximity sensing triggers a greeting or movement |
| User answers the eight profile questions with the joystick on the second Pi (double-click to redo them) | The daily vitamin D need and the user's sun estimate are personalised to skin colour, age, sunscreen, diet and health |
| User does the check-in: sun, supplement, foods | An animated ring shows today's vitamin D against the need, split into sun, food and supplement |
| Badge sees light while streaming | The health station's light strip and the web dashboard update live |
| User opens the Health tab on the web page | Six steps: profile, same sun different skin, today and this week, risk breakdown, the season, and for your doctor |
| User opens "For your doctor" | Seven-day indicators for vitamin D intake and daylight, NIH blood test ranges, questions to ask, and a printable summary |

### 4.2 Functional Prototype Demonstration

The core loop was demonstrated to the teaching team over Zoom at the functional check-off (week of December 1).

- On December 1, the real badge was worn outdoors and docked to the Raspberry Pi. The bridge transferred 493 records (about 45 minutes of bright light), and the sunflower reacted with its face, voice, and head movement.
- Check-off procedure and troubleshooting steps: [CHECKOFF.md](code/badge/dock/demo/CHECKOFF.md)
- Demo modes for visitors (long-press D1 = sunny day, D2 = dark day): [DEMO.md](code/badge/dock/demo/DEMO.md)

**Check-off video:** [Functional check-off recording](https://drive.google.com/file/d/1Fq05nITxBRt0wu3K4A71bqWxx9-syFFB/view?usp=sharing)

The final video, filmed with the finished prototype, is in [Section 8](#8-final-design).

### 4.3 Human Interaction Testing

**What we did:** At the final presentations on December 7, 2026, classmates and visitors tried the prototype themselves at our table: the badge, the sunflower and the web page. The showcase part of the [final video](#8-final-design) (from 5:26) was filmed there. Photos, videos and results are in [Section 7](#7-test-with-users).

---

## 5. Evidence of Technical Development

All code, firmware, CAD, and deployment scripts used in the final design are archived in [`code/`](code/).

### 5.1 System Architecture

**Badge (ESP32-S3 + LTR390)** → logs lux + UV once per minute → **magnetic USB-C dock** → `badge_dock.py` bridge on the Pi → `POST /api/sync` → **sunflower app** (scoring → servos, OLED face, voice, leaves) + **web page** (port 8000)

A second Raspberry Pi ("jarvis") with a joystick and a Mini PiTFT sits next to the flower and runs the vitamin D check-in. It first ran an optional rhythm game, which the check-in replaced.

**Health data path:** badge samples → `vitd.py` (personal vitamin D model) → `/api/health` on the sunflower Pi → the health station on jarvis (check-in, food log, live light) and the web page's Health tab. Both screens read and write the same profile and food log, so a food logged on the joystick appears on the dashboard and the other way round.

![Exploded view of the sunflower: faceplate, OLED, stem bracket, head servo, leaves and leaf servos, annular cover, base servo, internal mounting plate, pot housing, three VCNL4040 sensors, Raspberry Pi and base](images/exploded-view.png)

*Exploded view of the physical sunflower. The numbers name the parts, from the flower faceplate (01) to the base that holds the Raspberry Pi (13).*

### 5.2 Hardware

| Part | Connection | Code |
|---|---|---|
| Raspberry Pi 5 (official 27 W supply into the Pi's own USB-C) | | |
| Adafruit Servo pHAT (PCA9685) | Pi header; servo power from its USB-C | `code/sunflower/hw/servos.py` |
| 2× MG90S servo (pan + tilt) | pHAT ch 0 = pan, ch 1 = tilt | `code/sunflower/motions.py` |
| 2× servo for the leaves | pHAT ch 2 = left, ch 3 = right | `code/sunflower/hw/leaves.py` |
| SparkFun Qwiic mux TCA9548A (0x70) | pHAT Qwiic → mux Main | |
| 3× VCNL4040 proximity sensors | mux ch 3 / 6 / 7 (left / center / right) | `code/sunflower/hw/proximity.py`, `code/sunflower/tracker.py` |
| OLED 128×32 (face + week bars) | mux ch 1 | `code/sunflower/hw/face.py` |
| Adafruit I2C rotary encoder 4991 | mux ch 5 | `code/sunflower/hw/knob.py` |
| USB speaker | any USB port; Piper TTS voice | `code/sunflower/hw/voice.py` |
| USB webcam microphone | any USB port; records 7 s with `arecord` when the user talks to the flower on the web page | `code/web/talk.py` |
| Second Raspberry Pi 5 ("jarvis") + Qwiic joystick (I2C 0x20) + Mini PiTFT 135×240 + USB speaker | Own power supply; vitamin D check-in | [`code/jarvis/dlight_health/jarvis_health.py`](code/jarvis/dlight_health/jarvis_health.py) |
| Badge: Adafruit ESP32-S3 Reverse TFT Feather + LTR390 + 350 mAh LiPo | magnetic USB-C to the Pi | `code/badge/firmware/` |

Wiring photos: [`code/docs/wiring/`](code/docs/wiring/). 3D-printed parts: [`code/3D_printings/`](code/3D_printings/), [`code/cad/`](code/cad/), [badge enclosure](code/badge/enclosure/). Laser-cut flower face and leaves: [`fabrication/`](fabrication/).

### 5.3 3D-Printed Parts

We printed every part on Bambu Lab printers (X1 Carbon and H2S) with a 0.4 mm nozzle, 15% grid infill, and an automatic brim. The sliced project files are in [`code/3D_printings/`](code/3D_printings/). They open in Bambu Studio with the settings below already applied, so a part can be reprinted without setting anything up again.

| Part | Sliced file | Printer | Material | Layer height | Walls | Supports | Time | Filament |
|---|---|---|---|---|---|---|---|---|
| Pot body | `pot_body.gcode.3mf` | X1C | Bambu PLA Matte | 0.28 mm | 2 | None | 2 h 35 min | 143 g |
| Pot ring | `pot_ring.gcode.3mf` | X1C | Bambu PLA Matte | 0.28 mm | 2 | None | 54 min | 44 g |
| Bottom servo mount | `MG90S_base_fit.gcode.3mf` | X1C | Bambu PLA Matte | 0.20 mm | 2 | None | 28 min | 12 g |
| Top servo support | `MG90S_support.gcode.3mf` | X1C | Bambu PLA Matte | 0.20 mm | 2 | Tree (auto) | 47 min | 19 g |
| Stem (PLA) | `stem_v1.gcode.3mf` | H2S | Bambu PLA Matte | 0.20 mm | 3 | None | 1 h 43 min | 40 g |
| Stem (PETG) | `stem_petg.gcode.3mf` | H2S | Bambu PETG Basic | 0.20 mm | 3 | None | 4 h 9 min | 37 g |

The source models (`.stl`) are in the same folder. Note that `stem_v1` wobbled because the servo shaft carried all the side load, which led to the v2 base and stem described in Section 6.

Parts generated from code:

- **v2 base, v2 stem, and flower head**: [`code/cad/`](code/cad/) (build123d). Fit clearances are set once in `code/cad/params.py` (`FIT` and `PRESS`) and come from the calibration coupons in the same folder, printed in PLA at 0.2 mm with 15% infill and no supports.
- **Badge enclosure and dock cradle**: [`code/badge/enclosure/`](code/badge/enclosure/), with ready-to-print STLs in `out/`.

### 5.4 How the Sunflower Decides

`code/sunflower/logic/exposure.py` turns a day of samples into:

- **Bright minutes** (lux ≥ 1000), with a target of 30 minutes.
- **UV dose → rough vitamin D estimate**, with a target of 600 IU.
- **Score** = 0.7 × light + 0.3 × vitamin D.

The head lifts at a score of 0.7 or above, stays neutral at 0.35 or above, and droops below that. A UV dose of 2 SED or more triggers a sunscreen reminder. The device estimates and suggests only; it does not diagnose.

**The personal vitamin D model** (`code/web/vitd.py`) replaces the single 600 IU rule with an estimate for each user:

- **Daily need:** the NIH Recommended Dietary Allowance, 600 IU from age 1 to 70 and 800 IU over 70.
- **Vitamin D from the sun:** IU = (UV dose ÷ MED for the user's skin) × share of skin exposed × 10,000 IU × age factor × sunscreen factor.
  - MED, the UV dose that just reddens the skin, ranges from 200 J/m² for very fair skin to 1,000 J/m² for very dark skin (Fitzpatrick types I to VI).
  - Share of skin exposed: face and hands 10%, plus forearms 20%, T-shirt and shorts 35%.
  - Age factor: 0.5 over 70, because older skin makes about half as much.
  - Daily sunscreen: × 0.5, as people actually apply it.
- **Season:** when the noon sun is below 45°, the model counts no vitamin D from the sun and says so.
- **Food and supplements:** NIH amounts per serving for nine common foods (salmon, trout, UV mushrooms, fortified milk and more), filtered by the user's diet, plus the user's supplement dose.
- **Risk of falling short:** points for each factor, each shown with why it matters and what to do: winter, darker skin, over 70, BMI 30 or more, an absorption condition, a vegan diet, a week below the need, little time outside. Taking a supplement on most days removes points. 0–2 points is low, 3–4 moderate, 5 or more high. This is a guide for habits, not a diagnosis.
- **Seven-day indicators for a doctor:** days the need was met, where the vitamin D came from, bright-light minutes per day, light before noon, days with 15 or more minutes outside, and the average time of the first bright light.

### 5.5 How to Run

See [`code/README.md`](code/README.md) for how to run, deploy, and update the system. Quick start without hardware: `python3 -m sunflower.app --sim`. Tests: `python3 -m pytest -q tests`.

### 5.6 Where Everything Is

Everything needed to rebuild D-Light, by part:

| Part | What it does | Where |
|---|---|---|
| Badge firmware | CircuitPython on the ESP32-S3 Reverse TFT Feather: logs light and UV once a minute, answers the dock, demo days | [`code/badge/firmware/`](code/badge/firmware/README.md), record layout in [`RECORD_LAYOUT.md`](code/badge/firmware/RECORD_LAYOUT.md) |
| Dock bridge | Runs on the sunflower's Raspberry Pi; reads the docked badge and posts its records to the sunflower program | [`code/badge/dock/`](code/badge/dock/README.md), demo mode in [`code/badge/dock/demo/`](code/badge/dock/demo/DEMO.md) |
| Badge enclosure and dock cradle | Parametric case, flower lid and cable cradle (STL files included) | [`code/badge/enclosure/`](code/badge/enclosure/README.md) |
| Sunflower program | Raspberry Pi 5: servos for the head, OLED face, three proximity sensors, knob, voice, sync server | [`code/sunflower/`](code/sunflower/), team repository [Yuge-225/D-Light](https://github.com/Yuge-225/D-Light) |
| Second Pi ("jarvis") | Joystick and Mini PiTFT next to the flower. It first ran the rhythm game, then the vitamin D check-in replaced it | [`code/jarvis/`](code/jarvis/README.md) |
| Web flower | Browser page fed by the same data: today's sunlight, growth, streak, "Talk to the flower", and the Health tab (profile, skin comparison, food log, risk breakdown, season, summary for a doctor) | [`code/web/`](code/web/README.md), vitamin D model in [`vitd.py`](code/web/vitd.py) |
| Flower face | Printable faceplate for the OLED | [`fabrication/flower_face/`](fabrication/flower_face/) |
| Final video | Edit list, ffmpeg build script, text renderer and subtitle scripts | [`video/`](video/) |

### 5.7 Build Order

1. **Print the parts.** Print the small fit tests first, then the pot, ring, servo mounts and stem (settings in 5.3), and the badge case and dock cradle from [`code/badge/enclosure/out/`](code/badge/enclosure/out/).
2. **Cut the faceplate and leaves.** Use the files in [`fabrication/`](fabrication/).
3. **Build the flower.** Center the servos (`tools/servo_test.py --center`), fix the base servo mount in the pot, attach the stem, then fit the flower head and the two leaf servos.
4. **Wire the electronics.** Put the Servo pHAT on the Raspberry Pi (ch 0/1 = head, ch 2/3 = leaves). Plug the pHAT's Qwiic into the mux's Main port and every other board into a mux channel (table in 5.2). Power the Pi from its own USB-C supply, not through the pHAT.
5. **Set up the Pi.** Follow [`code/README.md`](code/README.md): install the voice model, calibrate the servos and leaves, install the boot services, then run the self-test.
6. **Build the badge.** Put the board, light sensor and battery in the case, flash the firmware ([`code/badge/firmware/README.md`](code/badge/firmware/README.md)), and fix the cradle next to the pot.
7. **Set up the second Pi** for the vitamin D check-in ([`code/jarvis/README.md`](code/jarvis/README.md)).
8. **Check the loop.** Dock the badge, and the flower should react. Troubleshooting: [`CHECKOFF.md`](code/badge/dock/demo/CHECKOFF.md).

---

## 6. Evidence of Iteration

| Problem found | Change made |
|---|---|
| Wireless badge-to-Pi transfer added complexity and failure points | Switched to a magnetic USB-C dock that both transfers data and charges the badge |
| The first LTR390 reading after switching between light and UV modes sometimes returned 0 | Added a 0.25 s settling delay |
| Powering the whole Pi through the Servo pHAT froze it when both servos moved | Gave the Pi its own 27 W supply |
| The OLED on the mux Main port added pull-ups that broke the proximity-sensor reads | Moved every board except the pHAT onto mux channels |
| The OLED failed after the boot-service setup (Dec 1) | Replaced the OLED and moved it to mux ch 1 |
| Stem v1 wobbled because the servo shaft carried all the side load; hot glue let go | Designed stem v2 + base v2: a collar takes the side load, and the horn is screwed rather than glued |
| The badge has no clock, so a reset loses the timing of earlier records | The bridge leaves out pre-restart records and reports how many it skipped |
| Visitors could not see the flower react without waiting for a real day of sunlight | Added a demo mode: a badge button long press acts out a sunny or a dark day ([`DEMO.md`](code/badge/dock/demo/DEMO.md)) |
| Classmates testing on Dec 7 saw that the product is about sunshine, but it did not explain what sunshine does for the body | Dec 9: linked sunlight to vitamin D. A personal vitamin D model, a Health tab on the web page, and vitamin D in the flower's morning brief and evening summary (team repository, commit `69d0860`) |
| Classmates found the rhythm game on the second Pi abrupt and unrelated to the rest of the product | Dec 9: replaced it with a vitamin D check-in on the same joystick and Mini PiTFT, which fits the sunlight theme (team repository, commit `dad51b0`) |
| A single 600 IU target treated everyone the same, although skin colour, age and diet change how much vitamin D a person makes or eats | Personal model: the need and the sun estimate depend on an eight-question profile, and the dashboard shows how the same sun gives each skin colour a different amount |
| The first profile asked about "skin in the sun", which was hard to understand when we tried it ourselves | Asked plainly instead: "Your skin colour?", from "Very fair" to "Very dark" |
| The first Health tab put everything on one page and felt crowded | Rebuilt it as six numbered steps with the profile first; later steps unlock once the profile is saved, and each step says in one line why it matters |
| A single risk level did not tell users what to change | The risk breakdown lists every factor with its points, why it matters and what to do, grouped into habits, body, and season |
| Users had nothing concrete to show a doctor | Added "For your doctor": seven-day vitamin D and daylight indicators, NIH blood test ranges, questions based on the profile, and a printable summary |

---

## 7. Test with Users

| | |
|---|---|
| Date / location | December 7, 2026, in class (final presentation / demo session) |
| Participants | About 6–7 classmates outside our team. All agreed to appear in photos and video. |
| What we observed | Participants tried the badge, the sunflower and the web page, and gave feedback on two points. |
| What participants said | The product is about sunshine, but it does not say what sunshine does for the body. The rhythm game on the second Pi felt abrupt and unrelated to the product. |

### Feedback and Our Response

| # | Suggestion from participants | What we changed on Dec 9 |
|---|---|---|
| 1 | The product is about sunshine, but it is not clear what sunshine does for the body. | We linked sunlight to vitamin D. A personal vitamin D model estimates the daily need and how much comes from sun, food and supplements. The web page has a new Health tab, and the flower mentions vitamin D in its morning brief and evening summary. |
| 2 | The rhythm game felt abrupt and had no connection to the product. | We replaced it with a vitamin D check-in on the same joystick and Mini PiTFT: today's sun, a supplement question, a food carousel and a result ring. The game's code stays in the repository. |

After making these changes on December 9, we asked classmates to try the system again. They found the vitamin D explanation clearer.

### Testing Photos

| | |
|---|---|
| ![Classmates looking at the D-Light web page together](images/user-testing/test-01.jpg) | ![A classmate using the web page while a teammate explains](images/user-testing/test-02.jpg) |
| ![A classmate trying the system while a teammate stands beside them](images/user-testing/test-03.jpg) | ![A classmate looking at the web page, with the sunflower and badge on the table](images/user-testing/test-04.jpg) |
| ![A classmate trying the badge with a phone light while a teammate points at it](images/user-testing/test-05.jpg) | ![Two classmates going through the web page and the physical controls](images/user-testing/test-06.jpg) |
| ![Classmates watching the sunflower move while a teammate operates the laptop](images/user-testing/test-07.jpg) | |

*Photos from the December 7 session: classmates outside our team trying the badge, the sunflower, and the web page.*

### Testing Videos

- [Testing video 1](https://drive.google.com/file/d/1Xjs8fMmRUmXuSlzqWRpsD_-eon4OjpNH/view?usp=share_link)
- [Testing video 2](https://drive.google.com/file/d/160E2UaDUlEmml15dASJHA5oVoRS8hnsF/view?usp=share_link)

---

## 8. Final Design

### Final Prototype

| | | |
|---|---|---|
| ![The final prototype on one desk: sunflower, docked badge, knob and laptop](images/final-design/final-01-setup.jpg) | ![The sunflower with its OLED face and leaves](images/final-design/final-02-flower.jpg) | ![The badge docked to the magnetic USB-C cable](images/final-design/final-03-badge-docked.jpg) |
| ![The badge lit by a phone light while docked](images/final-design/final-04-badge-light.jpg) | ![The web page showing today's sunlight against the goal and the live light from the badge](images/final-design/final-05-web-sunlight.jpg) | ![The "Talk to the flower" panel on the web page](images/final-design/final-06-talk-to-flower.jpg) |

*Photos of the final prototype: the whole setup, the sunflower, the docked badge, the badge under a phone light, the web page, and a conversation with the flower.*

The final design has three health touchpoints that share one set of data:

- **The sunflower** for feeling: its movement, face and voice reflect the day's light, and its morning brief sets a goal.
- **The health station** for a daily habit: a one-minute vitamin D check-in on the joystick, with a live light strip from the badge.
- **The Health dashboard** for understanding: a personal profile, the skin-colour comparison, today's and this week's vitamin D, a risk breakdown, the vitamin D season, and a summary to take to a doctor.

### Final Video

[![D-Light final video: the flower reacting as the docked badge sends in the day's sunlight](assets/video/d-light-final-poster.jpg)](assets/video/d-light-final.mp4)

[Watch or download the MP4](assets/video/d-light-final.mp4) · 5:45 · 1920×1080 · original sound with English subtitles, no music

The video walks through D-Light in eight steps, in the order we demo it. It then closes with the daily user flow, the design render and the class showcase. Most of it was filmed with the final prototype on December 9, 2026. The showcase part is from the class showcase on December 7. The sound is the original recording: a team member explains each feature, and the sunflower speaks for itself. The subtitles are burned in and labelled with who is speaking (the user or the sunflower). Visitors at the showcase spoke Chinese, so their lines are translated. Every cut falls in a pause, so no sentence is cut off.

| Time | Chapter | What you see |
|---|---|---|
| 0:00 | Title | |
| 0:04 | 01 · Morning | The badge comes off the dock, the flower wishes you a sunny day and reads the morning briefing: forecast, best time for sun, the day's goal |
| 1:00 | 02 · Conversation | Double-press the knob and ask; the flower answers aloud with the live weather |
| 1:29 | 03 · Presence and light | The head turns toward a hand, then follows a light like a real sunflower |
| 1:58 | 04 · The badge | Wear the badge during the day, dock it on its magnetic USB-C cable in the evening; the data goes to the flower and the web dashboard, and a light on the badge makes the flower dance |
| 3:17 | 05 · Daily summary | The flower compares the day with your goal and suggests when to catch light tomorrow |
| 3:32 | 06 · Vitamin D | The flower reports today's vitamin D and how to close the gap |
| 3:50 | 07 · New feature: vitamin D profile | The joystick on the second Pi sets skin tone, exposed skin, sunscreen and diet |
| 4:28 | 08 · New feature: food log | Log a vitamin D pill and meals; salmon covers the day |
| 5:12 | How it works | The daily user flow poster |
| 5:19 | Inside the flower | Exploded design render. The render shows a red pot; the built pot is blue. |
| 5:26 | Showcase, Dec 7 | Visitors trying the prototype |
| 5:40 | End | |

The video was cut with ffmpeg. The edit list, build script, text renderer and subtitle scripts are in [`video/`](video/). `transcribe.py` transcribes the clips with Whisper and `make_subs.py` turns that transcript, corrected by hand, into subtitles. `check_cuts.py` and `verify_final.py` check that no cut lands inside a word.

---

## 9. Reflection

### What we learned

**Hardware is fussy.** Most of our bugs showed up where parts meet: power, wiring and sensor timing. Each fix was small, but finding it took a while.

**3D printing is also mechanics.** A flower on a servo has to stay up. Our first stem kept wobbling and tipping over because the servo shaft carried all the side load. We ended up redesigning the stem and base several times, adding a collar and screwing the horn in instead of gluing it.

**Simpler is better.** Switching from wireless transfer to a magnetic USB-C dock removed a whole group of problems.

**Users see what we can't.** We made a product about sunshine, but testers didn't know why sunshine matters for the body, and they found the rhythm game random. We were too close to the idea to notice. Their feedback led us to vitamin D and a vitamin D check-in.

**Health tech has to be personal to be fair.** Once we modelled vitamin D, it was clear that one goal for everyone is wrong. The same 30 minutes of sun can cover one person's day and barely start another's. Asking about skin colour, age and diet made the advice more accurate. It also made us think about who a "default" user leaves out.

**Explain every number.** A score on its own tells people nothing to do. Giving each risk point a reason and a next step, and saying clearly what the device cannot do (measure vitamin D in the blood), made the dashboard more useful and more honest.

### What we wish we'd known

Keep one shared repository from the start. Our code ended up in several repos, and near the end it was hard to tell which copy was the latest.

---

## 10. Team Contributions

| Member | Contributions |
|---|---|
| Jiesen (Jason) Huang | Badge. Enclosure and fabrication. Sunflower program. Functional check-off. |
| Serena Tsai | Structure and 3D printing. User testing. Documentation and README. Final video. |
| Yuge Xu | Concept and exploration. Sunflower program. Web page and vitamin D. Structure and 3D printing. Final video. |
| Youzhu Jin | Concept and exploration. User testing. Documentation and README. Final video. |
| Zijii Zhang | Concept and exploration. Enclosure and fabrication. Structure and 3D printing. Final video. |
| Terence Zhang | Badge. Enclosure and fabrication. Structure and 3D printing. Functional check-off. Final video. |

---

## 11. Use of AI and Other Assistance

Our team used Claude (an AI assistant) during development in these places:

- **Writing code.** Claude helped write the badge firmware, the dock bridge, the Raspberry Pi program for the sunflower, the web page and the vitamin D check-in.
- **Debugging.** Claude helped us find and fix problems in both the hardware setup and the software.
- **CAD and fabrication files.** Claude helped write the scripts that generate the 3D-printed parts and the laser-cut designs.
- **Health content.** Claude helped look up and summarize public sources for the vitamin D model (NIH Office of Dietary Supplements amounts and reference ranges); we checked the numbers used against those sources.
- **Documentation.** Claude helped organize and format this README.

Initial concept sketches and idea exploration were done without AI.
