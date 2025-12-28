"""
This is where the set of tools for interacting with the Android device or emulator via ADB are defined. These are passed to the agents as tools they can use to perform actions on the device.
"""
import subprocess
import os
from datetime import datetime

from google.adk.tools.tool_context import ToolContext       #Needed for accessing shared states
from pathlib import Path        #Needed to convert image into bytes
from google.genai import types      #Needed for creating artifacts from images

# <<< AGENT TOOLS: DIRECTLY CALLABLE BY AGENTS >>>

async def prep_screenshot_for_artifact(tool_context: ToolContext) -> str:
    """
    Take a screenshot, convert it to an artifact, and return the filename of the saved artifact.
    :return: The name of the artifact, which can be used to load the artifact with the load artifact function.
    """
    # save_path = os.path.join(os.getcwd(), '_view_app')
    save_path = os.path.join(os.getcwd(), 'QualGent_Challenge/app_screenshots')
    filename = 'app_screenshot.png'
    screenshot_path = screenshot(save_path=save_path, filename=filename, return_path=True)
    # print(f"Screenshot saved: {screenshot_path}")
    artifact_name = await image_to_artifact(screenshot_path, tool_context)
    # print(f"Artifact saved: {artifact_name}")
    return artifact_name

def tap_screen(x: int, y: int):
    """
    Simulate a tap on the screen at the specified coordinates. The coordinates can be calculated using the calc_coordinates_from_screenshot function.
    X coordinate of 0 is the left edge of the screen, and Y coordinate of 0 is the top edge of the screen.

    : x: horizontal coordinate for the tap.
    : y: vertical coordinate for the tap.
    :return: None
    """
    # print('*'*10)
    # print(f'Tapping screen at: {x} {y}')
    # print('*'*10)
    command = ["adb", "shell", "input", "tap", str(x), str(y)]

    subprocess.run(command, check=True)

def swipe_screen(x1: int, y1: int, x2: int, y2: int, duration_ms: int = 300):
    """
    Simulate a swipe on the screen from one set of coordinates to another.

    : x1: Starting X coordinate for the swipe.
    : y1: Starting Y coordinate for the swipe.
    : x2: Ending X coordinate for the swipe.
    : y2: Ending Y coordinate for the swipe.
    : duration_ms: Duration of the swipe in milliseconds.
    :return: None
    """
    command = ["adb", "shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration_ms)]

    subprocess.run(command, check=True)

def input_text(text: str):
    """
    Input text into the currently focused input field.

    : text: The text to be input into the field.
    :return: None
    """
    command = ["adb", "shell", "input", "text", text.replace(" ", "%s")]

    subprocess.run(command, check=True)

def calc_coordinates_from_screenshot(relative_x_position: float, relative_y_position: float):
    """
    Calculate absolute screen coordinates based on relative positions from a screenshot.

    : relative_x_position: On a scale from 0 to 1, where 0 is the left edge and 1 is the right edge of the screen, the relative X position of the target on the screenshot.
    : relative_y_position: On a scale from 0 to 1, where 0 is the top edge and 1 is the bottom edge of the screen, the relative Y position of the target on the screenshot.
    :return: A tuple containing absolute X and Y coordinates.
    """
    width, height = screen_size()

    abs_x = int(relative_x_position * width)
    abs_y = int(relative_y_position * height)

    print(f'Coordinates calculated as: {abs_x} {abs_y}')

    return abs_x, abs_y

# <<< ADDITIONAL FUNCTIONS NOT CALLABLE BY AGENTS >>>

def screen_size():
    """
    Get the screen size of the Android device or emulator in pixels.

    :return: A tuple containing width and height of the screen.
    """
    command = ["adb", "shell", "wm", "size"]

    result = subprocess.run(command, capture_output=True, text=True, check=True)
    size_str = result.stdout.strip().split(":")[-1].strip()
    width, height = map(int, size_str.split("x"))
    return width, height

def screenshot(save_path=None, filename=None, return_path=False):
    """
    Take a screenshot of the Android device or emulator and save it to the specified path.

    : save_path: File path or directory where the screenshot will be saved. If None, the
      screenshot is saved in the current working directory with a timestamped filename.
    :return: None
    """
    # If no save_path provided, save in current working directory with timestamped name
    if save_path is None:
        if filename is None:
            filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        save_path = os.path.join(os.getcwd(), filename)
    else:
        # If a directory was provided, create a timestamped filename inside it
        if os.path.isdir(save_path):
            if filename is None:
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            save_path = os.path.join(save_path, filename)
    # save_path = os.path.join(save_path, filename)
    # print(f"Saving screenshot to: {save_path}")
    command = ["adb", "exec-out", "screencap", "-p"]

    with open(save_path, "wb") as f:
        subprocess.run(command, stdout=f, check=True)
    
    if return_path:
        return save_path

async def image_to_artifact(path: str, tool_context: ToolContext) -> str:
    """
    Loads a .png image and saves it as an artifact using the provided tool context.
    :path: Path to the .png image file.
    :tool_context: ToolContext object to save the image as an artifact.
    :return: The filename of the saved image artifact.
    """
    image_bytes = Path(path).read_bytes()
    # Create a Part object from the image bytes
    image_part = types.Part.from_bytes(data=image_bytes, mime_type='image/png') # Or other appropriate mime_type

    # Save the image as an artifact
    artifact_filename = "app_image.png"
    await tool_context.save_artifact(artifact_filename, image_part)

    return artifact_filename

def send_special_keyevent(keycode):
    """
    Send a special key event to the Android device or emulator. Example keycodes include:
    3 (HOME), 4 (BACK), 26 (POWER), 66(ENTER), etc.

    : keycode: The keycode of the special key event to send.

    :return: None
    """
    command = ["adb", "shell", "input", "keyevent", str(keycode)]

    subprocess.run(command, check=True)

def select_all_input_field():
    """
    Select all text in the currently focused input field.

    :return: None
    """
    # KEYCODE_A = 29, KEYCODE_CTRL_LEFT = 113
    command = ["adb", "shell", "input", "keyevent", "113", "29"]

    subprocess.run(command, check=True)

def backspace_input_field():
    """
    Press the backspace key in the currently focused input field.

    :return: None
    """
    # KEYCODE_DEL = 67
    command = ["adb", "shell", "input", "keyevent", "67"]

    subprocess.run(command, check=True)

def list_installed_packages():
    """
    List all installed packages on the Android device or emulator.

    :return: A list of installed package names.
    """
    command = ["adb", "shell", "pm", "list", "packages"]

    result = subprocess.run(command, capture_output=True, text=True, check=True)
    packages = [line.replace("package:", "").strip() for line in result.stdout.splitlines()]
    return packages

def install_apk(apk_path: str):
    """
    Install an APK on the Android device or emulator.

    : apk_path: Path to the APK file to be installed.
    :return: None
    """
    command = ["adb", "install -r", apk_path]

    subprocess.run(command, check=True)

def uninstall_apk(package_name: str):
    """
    Uninstall an APK from the Android device or emulator.

    : package_name: The package name of the app to be uninstalled.
    :return: None
    """
    command = ["adb", "uninstall", package_name]

    subprocess.run(command, check=True)

