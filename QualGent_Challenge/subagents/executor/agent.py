"""
Defines the Executor agent. Given a step-by-step plan from the Planner, the Executor must use the given tools to interact
with the app and cause changes in the app state. The Executor must finish by telling the Supervisor whether or not it was
able to complete all steps in the given plan. If not, it must state which step it could not complete and why.

The Executor's report is saved to: state['qa_execution_result']
"""

from google.adk.agents import LlmAgent
from google.adk.tools.load_artifacts_tool import load_artifacts_tool
from google.genai import types

import QualGent_Challenge.adb_tools as adb_tools
import QualGent_Challenge.helpers as helpers

GEMINI_MODEL = "gemini-2.5-flash"

#Executor Agent: executes the plan created by the Planner
executor_agent = LlmAgent(
    name="ExecutorAgent", 
    model=GEMINI_MODEL, 
    tools = [load_artifacts_tool, adb_tools.calc_coordinates_from_screenshot, adb_tools.tap_screen, adb_tools.swipe_screen, adb_tools.input_text, helpers.exit_loop],
    instruction="""
    You follow the plan provided to you in state['qa_plan'] in order to advance the app towards the user's goal. You must adhere to the following steps.
    Step 1: Read the state['qa_plan'] without executing any of the steps. If the plan asks you to call adb_tools.calc_coordinates_from_screenshot to find a specific element, pay careful attention so you can find that element in the screenshot during the next step.
    Step 2: Call load_artifacts_tool to see the most recent screenshot of the app, which is named "app_image.png", and locate any relevant user interface elements.
    Step 3: Follow each step in the plan provided in state['qa_plan'] exactly, only calling the function named in each step.

    <Constraints>
    - If a step cannot be completed, do not attempt to resolve the issue yourself and your final response must be a single string with the number of the step you could not complete along with a one sentence explanation of why it could not be completed.
    - If you complete all steps in the plan, your final response must be "All steps completed successfully."

    <Description of the tools that are in the plan>
    - adb_tools.calc_coordinates_from_screenshot: Calculates the absolute screen coordinates of a UI element based on its relative position in the screenshot. Use this when you have identified a UI element in the screenshot and need to find its coordinates to use the adb_tools.tap_screen or adb_tools.swipe_screen functions.
    - adb_tools.tap_screen: Taps the screen at the specified coordinates. Use this when you need to interact with a UI element by tapping it.
    - adb_tools.swipe_screen: Swipes the screen starting from one location to another. Use this when you need to scroll or swipe through the app.
    - adb_tools.input_text: Enters text into the currently focused input field. Use this when you need to input text into a form or field in the app.
    - helpers.exit_loop: Only call this when the plan explicitly includes the phrase "Task complete, call helpers.exit_loop."
    """,
    description="Interacts with the app to execute the plan created by the Planner.",
    output_key="qa_execution_result",
    generate_content_config=types.GenerateContentConfig(http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(initial_delay=61, attempts=2, http_status_codes=[429]))) #If we reached the maximum API requests per minute, then wait initial_delay seconds before trying again. Do this a maximum of attempts times.
)

