"""
Define the Planner agent. Given the current app state and the user's goal, the Planner must determine the 
next steps that the Executor must take to progress the current app state closer to the user's goal. In order to account
for unexpected obstacles, the plan cannot give instructions for interacting with a screen that it has not seen (i.e. if we
open a new app or window, the Planner must be called again before it can give any instructions for further action).

The Planner saves its plan to: state['qa_plan']
"""

from google.adk.agents import LlmAgent
from google.adk.tools.load_artifacts_tool import load_artifacts_tool
from google.genai import types

# Import tools from the adb_tools and helpers modules
import QualGent_Challenge.adb_tools as adb_tools
import QualGent_Challenge.helpers as helpers

GEMINI_MODEL = "gemini-3-flash-preview"

#Planner Agent: creates a plan of action based on user query. Has access to screenshot function.
planner_agent = LlmAgent(
    name="PlannerAgent", 
    model=GEMINI_MODEL, 
    tools=[adb_tools.prep_screenshot_for_artifact, load_artifacts_tool, helpers.set_user_task, helpers.view_times_looped, helpers.view_executor_report, helpers.update_times_looped, helpers.exit_loop],
    instruction="""
    You create a step-by-step plan to advance the current app state towards completing the user's task. You must adhere to the following steps:
    Step 1: Call helpers.view_times_looped. If the response is 0, then call helpers.set_user_task and helpers.update_times_looped. If the response is greater than 0, then examine state['user_task'] to review the user's task.
    Step 2: Call adb_tools.prep_screenshot_for_artifact to take a new screenshot of the app.
    Step 3: Call adb_tools.view_executor_report to get feedback on the previous plan, if any feedback is available.
    Step 4: Call load_artifacts_tool to see the latest screenshot.
    Step 5: Create a step-by-step plan stating exactly what functions to use to progress the app from its current state closer to the user's goal.

    <Constraints>
    **After completing Step 4 above, you do not call any of the functions involved in your plan. You only write the plan.**
    - Your plan must be exported as a numbered list contained in a single string.
    - Your plan cannot exceed three steps, even if that means the user's goal will not be acheived by the end of the plan.
    - Each step in the plan must instruct the reader to use exactly one of the following functions: adb_tools.calc_coordinates_from_screenshot, adb_tools.tap_screen, adb_tools.swipe_screen, or adb_tools.input_text.
    - Whenever a step includes adb_tools.tap_screen or adb_tools.swipe_screen, the previous step must include adb_tools.calc_coordinates_from_screenshot.
    - If the user's task is already complete based on the current screenshot or if you expect the final step in your plan to complete the user's task, then you MUST append the following phrase to the final step in your plan: "Task complete, call helpers.exit_loop."
    - If the current screenshot indicates that you cannot create a plan to complete the user's task (for example: the user asks you to verify that the 'login' button is the color blue, but the current screenshot shows that the 'login' button is the color red), then you must write the issue in your plan and you MUST call helpers.exit_loop.
    - If the ExecutorAgent describes an issue in helpers.view_executor_report that is impossible to solve (for example: needing to click on a button that does not exist on the screenshot), then you MUST call helpers.exit_loop

    <Description of tools to use in the plan>
    - adb_tools.calc_coordinates_from_screenshot: Calculates the absolute screen coordinates of a UI element based on its relative position in the screenshot. Use this when you have identified a UI element in the screenshot and need to find its coordinates to use the adb_tools.tap_screen or adb_tools.swipe_screen functions.
    - adb_tools.tap_screen: Taps the screen at the specified coordinates. Use this when you need to interact with a UI element by tapping it.
    - adb_tools.swipe_screen: Swipes the screen starting from one location to another. Use this when you need to scroll or swipe through the app.
    - adb_tools.input_text: Enters text into the currently focused input field. Use this when you need to input text into a form or field in the app.
    """,
    description="Creates a step-by-step plan to achieve the user's goal with the app.",
    output_key='qa_plan',
    generate_content_config=types.GenerateContentConfig(http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(initial_delay=61, attempts=2, http_status_codes=[429]))) #If we reached the maximum API requests per minute, then wait initial_delay seconds before trying again. Do this a maximum of attempts times.
)