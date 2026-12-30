from agent.agent_factory import build_agent, Ctx
from agent.prompts import SUPERVISOR, STATUS, REBOOKING, CANCELLATION
from agent.tool_registry import STATUS_TOOLS, REBOOKING_TOOLS, CANCELLATION_TOOLS


def create_agents(model, checkpointer=None):

    supervisor_agent = build_agent(
        SUPERVISOR, 
        model, 
        [], 
        checkpointer=checkpointer
        )
    
    status_agent = build_agent(
        STATUS, 
        model, 
        STATUS_TOOLS, 
        checkpointer=checkpointer
        )
    
    rebooking_agent = build_agent(
        REBOOKING, 
        model, 
        REBOOKING_TOOLS, 
        checkpointer=checkpointer
        )
    
    cancellation_agent = build_agent(
        CANCELLATION, 
        model, 
        CANCELLATION_TOOLS, 
        checkpointer=checkpointer
        )

    return {
        "supervisor": supervisor_agent,
        "status": status_agent,
        "rebooking": rebooking_agent,
        "cancellation": cancellation_agent
    }