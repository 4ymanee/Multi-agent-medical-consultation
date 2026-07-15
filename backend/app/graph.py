from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from app.state import MedicalState
from app.nodes.supervisor import supervisor_node
from app.nodes.diagnostic_agent import diagnostic_agent_node
from app.nodes.physician_review import physician_review_node
from app.nodes.report_agent import report_agent_node

# Create graph builder
builder = StateGraph(MedicalState)

# Add nodes
builder.add_node("supervisor", supervisor_node)
builder.add_node("diagnostic_agent", diagnostic_agent_node)
builder.add_node("physician_review", physician_review_node)
builder.add_node("report_agent", report_agent_node)

# Set entry point
builder.add_edge(START, "supervisor")

# Define conditional edges from supervisor
def route_supervisor(state: MedicalState) -> str:
    return state.get("next", "diagnostic_agent")

builder.add_conditional_edges("supervisor", route_supervisor, {
    "diagnostic_agent": "diagnostic_agent",
    "physician_review": "physician_review",
    "report_agent": "report_agent",
    "FINISH": END,
})

# Define edges from other nodes back to supervisor to re-evaluate state
builder.add_edge("diagnostic_agent", "supervisor")
builder.add_edge("physician_review", "supervisor")
builder.add_edge("report_agent", "supervisor")

# Configure checkpointer and interruptions
memory = MemorySaver()

# Compile the graph
graph = builder.compile(
    checkpointer=memory,
    interrupt_before=["physician_review"]
)
