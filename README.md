# Sort-o-Tron 3000

A live robotics & AI icebreaker for School of Computing visits. Students join on their phones, answer 7 quick "ground or sky" questions, and the big screen splits them into two equal teams: the **Byte Hounds** (start with the Spot demo) and the **Cloud Gliders** (start with Birdly VR).

## Running it
1. Open the GitHub Pages link for this repo on the presentation PC and click **Start a new game**.
2. Students scan the QR code (or open the link and type the 4-letter code) and enter their first name.
3. Press **Next** (or →) through the questions. After the last one, the teams are revealed. Click a name to move it to the other team.
4. Click **End & clear data** when finished.

Test on the venue Wi-Fi beforehand. If phones can't connect, pick a backup under "Connection server", or have students use mobile data.

## Editing questions
Edit the `QUESTIONS` list near the top of the last `<script>` in `index.html`. Mark each answer `k:"s"` (ground / Byte Hounds) or `k:"b"` (sky / Cloud Gliders).

Players sync through a public MQTT broker over WebSockets. Only first names are sent, and they're wiped by **End & clear data**.
