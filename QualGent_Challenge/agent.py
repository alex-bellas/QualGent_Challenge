"""
Define the root_agent as a SequentialAgent. Using Google adk development tools (like 'adk run' or 'adk web') require there to be
a root_agent to call. The SequentialAgent organizes the 3 subagents (Planner, Executor, Supervisor), ensuring they run 
sequentially and can access shared state information. The LoopAgent allows the Planner and Executor to act iteratively
until the task is complete, allowing them to handle unexpected situations as they occur.
"""

from google.adk.agents import LoopAgent, SequentialAgent

# from . import specialized_agents
from QualGent_Challenge.subagents.planner.agent import planner_agent
from QualGent_Challenge.subagents.executor.agent import executor_agent
from QualGent_Challenge.subagents.supervisor.agent import supervisor_agent

# LoopAgent: Iterates over the Planner and Executor until the task is Passed or Failed
action_agent = LoopAgent(
    name="action_agent",
    sub_agents=[planner_agent, executor_agent],
    description="A workflow that iteratively creates and executes a plan until the task is complete.",
    max_iterations=5    #Abort if task not complete after max_iterations
)

# Sequential Agent: Combines Planner, Executor, and Supervisor agents in sequence enabling workflow
root_agent = SequentialAgent(
    name="lead_quality_assurance_agent",
    sub_agents=[action_agent, supervisor_agent],
    description="A pipeline that creates a plan, executes it, and verifies the results for a quality assurance task."
)
