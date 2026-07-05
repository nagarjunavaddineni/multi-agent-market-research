from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents import (
    research_agent,
    planning_agent,
    writer_agent,
    reviewer_agent
)


class AgentState(TypedDict):
    topic: str
    research: str
    plan: str
    report: str
    final_report: str


def research_node(state):
    research = research_agent(state["topic"])

    return {
        "research": research
    }


def planning_node(state):
    plan = planning_agent(state["research"])

    return {
        "plan": plan
    }


def writer_node(state):
    report = writer_agent(
        state["research"],
        state["plan"]
    )

    return {
        "report": report
    }


def reviewer_node(state):
    final_report = reviewer_agent(
        state["report"]
    )

    return {
        "final_report": final_report
    }


workflow = StateGraph(AgentState)

workflow.add_node(
    "research_agent",
    research_node
)

workflow.add_node(
    "planning_agent",
    planning_node
)

workflow.add_node(
    "writer_agent",
    writer_node
)

workflow.add_node(
    "reviewer_agent",
    reviewer_node
)

workflow.set_entry_point(
    "research_agent"
)

workflow.add_edge(
    "research_agent",
    "planning_agent"
)

workflow.add_edge(
    "planning_agent",
    "writer_agent"
)

workflow.add_edge(
    "writer_agent",
    "reviewer_agent"
)

workflow.add_edge(
    "reviewer_agent",
    END
)

app = workflow.compile()