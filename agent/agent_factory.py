from dataclasses import dataclass
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from agent.prompts import AgentSpec, SUPERVISOR, STATUS, REBOOKING, CANCELLATION


@dataclass
class Ctx:
    pnr: str  # set by your login, never by the model


def build_agent(spec: AgentSpec, model, tools, checkpointer=None):
    """Same code for every agent. Only the spec and tools change."""
    agent = create_agent(
        model=model, tools=tools, system_prompt=spec.system_prompt,
        context_schema=Ctx, checkpointer=checkpointer, name=spec.name)
    return agent





