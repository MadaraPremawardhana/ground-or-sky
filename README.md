# Sort-o-Tron 3000

A live robotics & AI icebreaker for School of Computing visits. Students join on their phones, answer 10 fun this-or-that questions, and Sort-o-Tron splits them into two equal teams of people who answered alike: the **Byte Hounds** (start with the Spot demo) and the **Cloud Gliders** (start with Birdly VR).

## Running it
1. Open the GitHub Pages link for this repo on the presentation PC and click **Start a new game**.
2. Students scan the QR code (or open the link and type the 4-letter code) and enter their first name.
3. Press **Next** (or →) through the questions. After the last one, the teams are revealed. Click a name to move it to the other team.
4. Click **End & clear data** when finished.

Test on the venue Wi-Fi beforehand. The big screen connects to four free public servers at once (shiftr.io on port 443, EMQX, HiveMQ, Mosquitto) and shows how many are up; the QR code points phones at one that works, and phones switch to another server by themselves if theirs fails. If none connect on the venue Wi-Fi, have students use mobile data.

## Narrator voice
The big screen has a recorded quiz-host voice ("Fable", made with the open-source Kokoro neural voice): 73 short clips in `audio/`. It welcomes players, reads each question and both answers (the 20-second timer starts when it finishes), warns and ticks in the last 5 seconds, comments on the result, and announces the teams and brain-twins. Use **Voice on/off** in the top bar and **Test sound** in the lobby. Phones stay silent. If a clip can't load, the browser's own voice reads the same line.

To change what it says, edit `tools/narration_script.py` and re-record with Kokoro (`python3 narration_script.py audio/`), then copy the new line texts into `CLIP_TEXT` in `index.html`. If you change a question, re-record its `q<n>` and `most_<n>_a/b` clips.

## How the teams are made
Each player's 10 answers are compared with everyone else's. Up to 20 players, Sort-o-Tron tries every possible equal split and keeps the one where team-mates disagree least (beyond 20 it uses a swap-based search). The team that leaned more towards the robot dog on the last question becomes the Byte Hounds. The reveal also shows each player's "brain-twin" (closest match) and the room's most divisive question.

## Editing questions
Edit the `QUESTIONS` list near the top of the last `<script>` in `index.html`. Keep the question marked `team:true` (its first option, the robot dog, means Byte Hounds).

Players sync through public MQTT brokers over WebSockets. Only first names are sent, and they're wiped by **End & clear data**.
