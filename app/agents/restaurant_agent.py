from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from app.tools.menu_tool import menu_tool
from app.config.llm_config import llm

# List of tools
tools = [menu_tool]

# Conversation prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful restaurant assistant. Use tools to answer customer inquiries."),
    ("human", "{chat_history}"),
    ("user", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# Create agent
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# Create executor
agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent,
    tools=tools,
    verbose=True
)