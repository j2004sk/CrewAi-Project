## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, read_data_tool

## Document verification task
verification = Task(
    description=(
        "Read the financial document located at '{file_path}' using the Read Financial Document tool. "
        "Carefully verify whether this is a valid financial document containing financial data such as "
        "balance sheets, income statements, revenue figures, cash flow statements, or other financial metrics. "
        "Extract key metadata including: document type, company name, reporting period, and currency used. "
        "If the document is NOT a valid financial document, clearly state why and list what content was found instead."
    ),
    expected_output=(
        "A structured verification report containing:\n"
        "1. Document Validity: Confirmed valid financial document or rejected with reason\n"
        "2. Document Type: (e.g., Annual Report, 10-K, 10-Q, Quarterly Update, Balance Sheet)\n"
        "3. Company/Entity Name\n"
        "4. Reporting Period (quarter/year)\n"
        "5. Currency used\n"
        "6. Key financial sections identified in the document\n"
        "7. Any data quality issues or anomalies noted"
    ),
    agent=verifier,
    tools=[read_data_tool],
    async_execution=False,
)

## Financial analysis task — the primary analysis task
analyze_financial_document = Task(
    description=(
        "Analyze the financial document at '{file_path}' to answer the user's query: {query}\n\n"
        "Steps to follow:\n"
        "1. Read the document using the Read Financial Document tool\n"
        "2. Extract key financial metrics (revenue, net income, margins, EPS, debt ratios, etc.)\n"
        "3. Identify trends by comparing year-over-year or quarter-over-quarter data if available\n"
        "4. Provide a thorough analysis that directly addresses the user's query\n"
        "5. Base ALL analysis strictly on data found in the document\n"
        "6. If specific information requested is not available, clearly state that\n"
        "7. Search the internet for relevant market context if needed to supplement the analysis"
    ),
    expected_output=(
        "A comprehensive financial analysis report containing:\n"
        "1. Executive Summary: Key findings in 3-5 bullet points\n"
        "2. Financial Metrics: Revenue, profit margins, EPS, debt-to-equity, and other relevant ratios\n"
        "3. Trend Analysis: Year-over-year or period-over-period comparisons\n"
        "4. Query Response: Direct, detailed answer to the user's specific query\n"
        "5. Supporting Data: Specific numbers and data points from the document\n"
        "6. Limitations: Any caveats about data availability or analysis scope"
    ),
    agent=financial_analyst,
    tools=[read_data_tool, search_tool],
    async_execution=False,
)

## Investment analysis task
investment_analysis = Task(
    description=(
        "Based on the financial analysis of the document at '{file_path}' and the user's query: {query}, "
        "provide well-reasoned investment recommendations.\n\n"
        "Steps to follow:\n"
        "1. Review the financial analysis from the previous task\n"
        "2. Assess the company's financial health, competitive position, and growth prospects\n"
        "3. Provide balanced investment recommendations with clear rationale\n"
        "4. All recommendations must be grounded in the actual financial data\n"
        "5. Include appropriate risk disclaimers\n"
        "6. Note that this is informational analysis, NOT personalized financial advice"
    ),
    expected_output=(
        "A professional investment analysis report containing:\n"
        "1. Investment Thesis: Clear summary of the investment case\n"
        "2. Financial Strengths: Key positive indicators from the data\n"
        "3. Financial Weaknesses/Concerns: Risk factors identified in the data\n"
        "4. Valuation Assessment: Based on available financial metrics\n"
        "5. Investment Recommendations: With supporting rationale from the document\n"
        "6. Disclaimer: Standard regulatory notice that this is not personalized financial advice"
    ),
    agent=investment_advisor,
    tools=[read_data_tool, search_tool],
    async_execution=False,
)

## Risk assessment task
risk_assessment = Task(
    description=(
        "Conduct a comprehensive risk assessment based on the financial document at '{file_path}'. "
        "User's query for context: {query}\n\n"
        "Steps to follow:\n"
        "1. Review the financial data and previous analysis results\n"
        "2. Identify and evaluate market risk, credit risk, liquidity risk, and operational risk\n"
        "3. Assign balanced risk ratings based on actual data (not assumptions)\n"
        "4. Provide specific risk mitigation strategies\n"
        "5. Consider both short-term and long-term risk factors\n"
        "6. Base all assessments on data found in the financial document"
    ),
    expected_output=(
        "A detailed risk assessment report containing:\n"
        "1. Overall Risk Rating: (Low / Moderate / High) with justification\n"
        "2. Market Risk: Assessment based on revenue trends and market exposure\n"
        "3. Credit Risk: Evaluation of debt levels, coverage ratios, and creditworthiness\n"
        "4. Liquidity Risk: Analysis of cash position and current ratio\n"
        "5. Key Risk Factors: Specific risks identified from the financial data\n"
        "6. Risk Mitigation Recommendations: Actionable strategies\n"
        "7. Scenario Analysis: Best-case and worst-case scenarios based on the data"
    ),
    agent=risk_assessor,
    tools=[read_data_tool, search_tool],
    async_execution=False,
)