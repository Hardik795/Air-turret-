 Welcome to "A.S.S. II" - The Automated Sentry System II

Congratulations! You've made it here, and that means you’re either a fan of my YouTube channel, "The Woodshed TV," or you accidentally clicked on something and are too polite to close it. Either way, welcome to the second iteration of the Automated Sentry System, lovingly nicknamed "A.S.S. II."

This README will walk you through setting up and running the code for your very own airsoft turret. By the time you’re done, you’ll be the proud owner of a turret that detects and tracks people (or, you know, anything vaguely person-shaped).

 DISCLAIMER
If you mess this up, I am not responsible for your turret deciding to turn against you. Or your family. Or your pets. Proceed with caution and maybe have a fire extinguisher nearby, just in case.
This project was made by a certified idiot, and is by no means complete in any way. You will definitely have to tweak it and improve on it for it to work well at all. It's a miraicle mine even worked. 
---

 What You’ll Need

 Hardware:
- A computer with a webcam (don’t expect your potato laptop from 2009 to handle this, though).
- An Arduino-compatible microcontroller (for controlling the turret).
- A laser turret or airsoft turret that you’ve built.
- USB cables and connectors for all your devices.
- All of the materials listed in the bill of materials included in the hardware section. Some of the hardware I used to build it was just stuff I had in my workshop, so whatever you can use to make it work should do. 

 Software:
1. Python 3.7 or later installed on your machine.
2. The following Python libraries:
   - `opencv-python`
   - `numpy`
   - `pyserial`
3. The "deploy.prototxt" and "mobilenet_iter_73000.caffemodel" files (you’ll find these online or wherever you found this README).
4. This very project folder.

---

 Setting Up A.S.S. II (Yes, You’re in Charge of A.S.S.)

 Step 1: Get Your Files in Order
1. Create a project folder on your computer. Name it something responsible like `ASS_II` (or "Totally_Not_Sketchy_Code").
2. Place the following files in this folder:
   - `deploy.prototxt`: The configuration file for the MobileNet SSD model.
   - `mobilenet_iter_73000.caffemodel`: The pre-trained model weights.
   - The Python script (that masterpiece you’ve already saved).
   - Any other supplementary files (like this README, because why not?).

 Step 2: Install Dependencies
1. Run the script "install_dependencies.py" in the A.S.S. II folder

2. Celebrate when it doesn’t throw an error. If it does, Google is your new best friend.

 Step 3: Send to Arduino and Check Your Hardware
Open the Arduino file in the Arduino IDE and send it to the microcontroller. Make sure it compiles and successfully Downloads.
Make sure your webcam is connected and your turret isn’t pointing directly at you. (Seriously, do NOT skip this step.)

 Step 4: Update the Script
1. Open the Python script.
2. Replace the placeholder values:
   - Update the `scriptDir` variable with the path to your project folder.
   - Set the correct serial port for your Arduino (e.g., `COM5` or `/dev/ttyUSB0`).
3. Save your changes.

 Step 5: Run the Script
1. Open a terminal/command prompt.
2. Navigate to your project folder.
3. Run the script:
   python ASS_II_PC.py

4. Watch in awe as the turret comes to life and starts detecting people.

---

 Troubleshooting

 Common Problems:
1. **"The webcam isn’t working!"**
   - Did you plug it in? (I’m required to ask.)
   - Make sure your webcam isn’t being used by another app.

2. **"The turret isn’t moving!"**
   - Check the serial connection.
   - Make sure your Arduino is powered and properly configured.

3. **"The turret moves but it’s not tracking!"**
   - Double-check that the model files (`deploy.prototxt` and `mobilenet_iter_73000.caffemodel`) are in the correct folder.

4. **"It’s pointing at the neighbor’s cat!"**
   - Lower the detection confidence threshold (or consider apologizing in advance).

---

 Final Notes
- This project is meant for educational purposes only. If you use it for anything nefarious, I’ll deny everything.
- Remember, with great power comes great responsibility… and probably a lot of confused neighbors.

Thanks for supporting "The Woodshed TV" and my Patreon! Have fun with A.S.S. II, and may your aim be true (or at least harmless).

