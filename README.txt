MANUSCRIPTX - QUICK START
=========================

1. Extract the ManuscriptX folder to your Desktop.
2. Open CMD and run:

   cd %USERPROFILE%\Desktop\ManuscriptX

3. Create and activate a virtual environment (if you have not already):

   py -3.13 -m venv .venv
   .venv\Scripts\activate

4. Install dependencies:

   python -m pip install opencv-python numpy pillow matplotlib

5. Run the application:

   python main.py

To open using IDLE:
- Activate the same environment in CMD.
- Run: python -m idlelib
- In IDLE, open ManuscriptX/main.py and press F5.

IMPORTANT:
- Upload a document image using the Upload Document button.
- Select a category and operation, then click Apply Operation.
- Gamma parameter: try 0.7, 1.0 or 1.5.
- Zoom parameter: try 1.5 to enlarge or 0.7 to reduce.
- Binary threshold parameter: try values between 80 and 200.
- Reset returns to the original image.
- Save Result exports the current processed image to outputs or a chosen location.

This is the first functional build. Auto Restore is a general-purpose pipeline and
will not perfectly restore every manuscript. Review and adjust individual operations
for each document. It enhances image appearance; it does not recover missing text.
