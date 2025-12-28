**DATE:** December 28, 2025

**TO:** QualGent Hiring Team

**FROM:** Alex Bellas

**SUBJECT:** Choosing Google's Agent Development Kit (ADK) as an agent framework

Using an agent framework gives access to a library of functions designed to facilitate interaction with an AI agent. Like any other library, each agent framework has its benefits and drawbacks. Google's ADK is a relatively new agent framework, but it provides a high level package that emphasizes accessibility to a new user, an active community with ample access to online tutorial resources within the Google ecosystem, and compatibility with other packages (such as LangChain) for more refined control of the agent structure.

Google's ADK is part of a market-wide push to make AI tools more accessible to the general public. Therefore, it provides a very high level, intuitive approach to building multi-agent systems and providing custom tools to those agents. This allows the user to create a LLM agent with a single function call and to combine agents into a workflow with shared state information by creating a SequentialAgent, LoopAgent, or ParallelAgent and passing the LLM agents as subagents. Furthermore, using *adk web* to run the system gives access to development tools in the form of a Web UI. There, the user can talk with the agent, view all the function calls/LLM requests of the agent, and see all the state information as it updates. This makes it significantly easier to refine the agent's instructions and to avoid wasting resources with unnecessary tool calls or API requests.

Additionally, Google has a significant interest in developing its ADK to increase its share of the AI market. There are many online tutorials available that include explanations along with fully worked out examples in Google Colab notebooks that can be opened and experimented with. This makes it very easy to test out new structures, function arguments, or workflow agents. The vested interest of Google in making ADK a success also means that the developers are very responsive on message boards and that the framework is unlikely to be abandoned in the near future.

Finally, Google's ADK is compatible with other packages, such as LangChain. LangChain is a very robust library for working with AI agents and has a massive online community for trouble-shooting issues. The drawback to ADK being accessible to a new user is that it does a lot behind the scenes and doesn't give as much control over the finer details of the system, but its compatibility with outside packages allows for the use of other libraries to regain that control.

In summary, Google's ADK provides access to a library of high level functions that make it easy to create a multi-agent system quickly. Its development tools enable detailed tracking of each agent's thought process while refining the agent's instructions. While the ADK is relatively new and has some documentation issues, this is balanced by the responsiveness of the developers and its native compatibility with the Google ecosystem and free Gemini resources.
