"""
These are general tools that will help the agents communicate and stay on task by writing to and reading from their 
shared state as subagents of the same LoopAgent. These functions are not specific to using an Android emulator.
"""

import subprocess
import os
from datetime import datetime

from google.adk.tools.tool_context import ToolContext       #Needed for accessing shared states

# <<< AGENT TOOLS: DIRECTLY CALLABLE BY AGENTS >>>

#A tool to increment the number of times we have looped so far
def update_times_looped(tool_context: ToolContext):
    """
    Adds 1 to the state['times_looped'], indicating that we have looped one additional time.
    """
    if 'times_looped' in tool_context.state:
        tool_context.state['times_looped'] += 1
    else:
        tool_context.state['times_looped'] = 1

# A tool to signal that the loop should terminate
def exit_loop(tool_context: ToolContext):
  """
  Call this function if the user's task has been completed successfully or if no progress has been made since the last time you were called.
  """
  print(f"  [Tool Call] exit_loop triggered by {tool_context.agent_name}")
  tool_context.actions.escalate = True
  return {}

#A tool to see how many times we have iterated so far in the LoopAgent
def view_times_looped(tool_context: ToolContext):
    """
    Returns the value of state['times_looped'], which is the integer number of the times that the LoopAgent has iterated. If this is the first iteration, the value will be 0.
    """
    if 'times_looped' not in tool_context.state:
        tool_context.state['times_looped'] = 0
    return tool_context.state['times_looped']

def set_user_task(user_task: str, tool_context: ToolContext):
    """
    Saves the prompt that the user has given to a state variable: state['user_task']
    
    :user_task: The prompt given by the user describing the task that needs to be completed.
    """
    tool_context.state['user_task']=user_task
    # print('*'*10)
    # print(f'User task set to: {user_task}')
    # print('*'*10)

def view_executor_report(tool_context: ToolContext) -> str:
    """
    Returns a string containing the output of the ExecutorAgent after attempting to complete the previous plan. This string will contain one of the following:
    1) "No report available." This response indicates that this task has not been attempted yet, and no feedback is available.
    2) "All steps completed successfully." This response indicates that all steps in the previous plan were completed successfully.
    3) "<step number> <description of issue>." If the ExecutorAgent failed to complete any step in the previous plan, it will report the step number along with a one sentence explanation of the issue it encountered.

    :return: A string describing the executor's performance with the previous plan.
    """
    if 'qa_execution_result' not in tool_context.state:
        return "No report available."
    return tool_context.state['qa_execution_result']
