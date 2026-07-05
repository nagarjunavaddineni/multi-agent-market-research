from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()


def call_agent(instructions, input_text):
    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=instructions,
        input=input_text
    )

    return response.output_text


def research_agent(topic):
    print("\nResearch Agent is working...")

    instructions = """
    You are a market research analyst.

    Analyze the company and market topic provided by the user.

    Identify:
    - company overview
    - market trends
    - major products
    - competitors
    - growth opportunities
    - business risks

    Clearly separate confirmed information from assumptions.
    """

    return call_agent(instructions, topic)


def planning_agent(research):
    print("\nPlanning Agent is working...")

    instructions = """
    You are a business report planning agent.

    Review the market research provided.

    Create a clear market research report structure.

    Include:
    - Executive Summary
    - Company Overview
    - Market Trends
    - Competitive Landscape
    - Growth Opportunities
    - Risks
    - Conclusion

    Return only the report plan.
    """

    return call_agent(instructions, research)


def writer_agent(research, plan):
    print("\nWriter Agent is working...")

    instructions = """
    You are a professional market research report writer.

    Write a detailed business report.

    Follow the provided report plan.

    Use the research information provided.

    Do not invent specific financial numbers or unsupported facts.
    """

    input_text = f"""
    RESEARCH:

    {research}

    REPORT PLAN:

    {plan}
    """

    return call_agent(instructions, input_text)


def reviewer_agent(report):
    print("\nReviewer Agent is working...")

    instructions = """
    You are a senior market research report reviewer.

    Review the report.

    Check:
    - clarity
    - structure
    - unsupported claims
    - repeated information
    - business language

    Correct the report.

    Return the complete corrected final report.
    """

    return call_agent(instructions, report)