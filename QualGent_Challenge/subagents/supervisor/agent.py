"""
Defines the Supervisor agent. Given the current state of the app and the user's goal, the Supervisor must determine whether
or not the user's goal has been accomplished and report back to the user. The Supervisor has access to the Planner's plan
and the Executor's report to help it decide if we are stuck or if progress has been made since it was last checked.
"""

from google.adk.agents import LlmAgent
from google.adk.tools.load_artifacts_tool import load_artifacts_tool
from google.genai import types

import QualGent_Challenge.adb_tools as adb_tools
import QualGent_Challenge.helpers as helpers


GEMINI_MODEL = "gemini-2.5-flash-lite"

#Supervisor Agent: validates final state and logs results. Has access to screenshot function to check final state
supervisor_agent = LlmAgent(
    name="SupervisorAgent", 
    model=GEMINI_MODEL, 
    tools=[adb_tools.prep_screenshot_for_artifact, load_artifacts_tool, helpers.exit_loop, helpers.view_times_looped, helpers.update_times_looped],
    instruction="""
    You are a quality assurance supervisor agent whose job it is to verify whether or not the user's task has been completed appropriately. When called, you must complete the following tasks:
    Step 1: Examine the state['user_task'] to understand the task the user wants to accomplish in the app.
    Step 2: Use adb_tools.prep_screenshot_for_artifact and load_artifacts_tool to get a current screenshot of the app state and view it.
    Step 3: Determine whether or not the current app state satisfies the user's task requirements.

    <Constraints>
    - You can only call adb_tools.prep_screenshot_for_artifact exactly once.
    - If the user's task was completed, then you must tell the user "No bug detected."
    - If the user's task was not completed, then you must tell the user "Bug detected" along with a one sentence explanation of the issue. You may use the state['qa_execution_result'] and the state['qa_plan'] to help describe the issue.

    The plan: state['qa_plan']
    The task: state['user_task']
    The executor's previous report on its completion of the given plan: state['qa_execution_result']
    """,
    description="Validates final state and logs results.",
    generate_content_config=types.GenerateContentConfig(http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(initial_delay=61, attempts=2, http_status_codes=[429]))) #If we reached the maximum API requests per minute, then wait initial_delay seconds before trying again. Do this a maximum of attempts times.
)
