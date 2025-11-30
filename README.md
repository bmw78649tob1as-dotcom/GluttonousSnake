FingerCursor Snake Game

A simple demo that uses basic computer vision to control a snake game with your fingertip. The focus is on the image‐processing pipeline (skin segmentation, fingertip detection, simple tracking), not on complex game logic.

1. Environment
   Python
   Tested with Python 3.9–3.11.

Dependencies
Main packages:

* opencv-python
* numpy

Install everything with:
python -m venv venv


.\\venv\\Scripts\\activate  
pip install -r requirements.txt

2. How to Run
   From the project root folder GluttonousSnake/:
   .\\venv\\Scripts\\activate  
   python run\_game.py

A camera window will open.



3. How to Play
   Start menu
   At launch you see a semi-transparent overlay with a big START button in the center. Move your fingertip into the button area and make a small downward tap motion in the air. This “air tap” starts a new game.

Control the snake
Extend one index finger so that the system can see your hand. The detected fingertip becomes the snake's head; the snake follows your fingertip. Move your finger around to guide the snake and eat the donut (donut.png) to increase the score.

Gesture to return to the menu
In the top-right corner there is a rectangle labeled SHAKE HERE TO MENU. Move your fingertip into this zone and quickly shake left–right–left inside the zone. When this motion pattern is detected, the current game ends and you return to the START menu.

Quit the program
Press CTRL+C while the main window is focused.

