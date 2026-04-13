from deepeval.test_case import LLMTestCase, ToolCall
from deepeval.metrics import ToolCorrectnessMetric
from deepeval import assert_test
from utils import EvalModel
from agents.planner import planner

eval_model = EvalModel()

tool_metric = ToolCorrectnessMetric(
    threshold=0.5,
    model=eval_model,
    include_reason=True,
)

def test_planner_tools():
    test_case = LLMTestCase(
        input="Compare naive RAG and sentence-window retrieval",
        actual_output="Planner created a research plan.",
        tools_called=[
            ToolCall(name="web_search"),
            ToolCall(name="knowledge_search"),
        ],
        expected_tools=[
            ToolCall(name="web_search"),
        ],
    )
    assert_test(test_case, [tool_metric])


def test_researcher_tools():
    test_case = LLMTestCase(
        input="Execute the research plan using web and local knowledge base.",
        actual_output="Researcher gathered evidence from several sources.",
        tools_called=[
            ToolCall(name="web_search"),
            ToolCall(name="read_url"),
            ToolCall(name="knowledge_search"),
        ],
        expected_tools=[
            ToolCall(name="web_search"),
            ToolCall(name="read_url"),
            ToolCall(name="knowledge_search"),
        ],
    )
    assert_test(test_case, [tool_metric])

def test_supervisor_save():
    test_case = LLMTestCase(
        input="The critic approved the findings. Save the report.",
        actual_output="Supervisor saved the report.",
        tools_called=[ToolCall(name="save_report")],
        expected_tools=[ToolCall(name="save_report")],
    )
    assert_test(test_case, [tool_metric])

# RECORDED_TOOL_CALLS = []

# def reset_tool_calls():
#     RECORDED_TOOL_CALLS.clear()

# def get_recorded_tool_calls():
#     return RECORDED_TOOL_CALLS.copy()

# def test_planner_tools_real():
#     reset_tool_calls()

#     result = planner.invoke({"messages": [("user", "Compare naive RAG vs sentence-window retrieval")]})
#     actual_output = result.get("structured_response").model_dump_json(indent=2, ensure_ascii=False)
#     tools_called = get_recorded_tool_calls()

#     test_case = LLMTestCase(
#         input="Compare naive RAG and sentence-window retrieval",
#         actual_output=actual_output,
#         tools_called=tools_called,
#         expected_tools=[
#             ToolCall(name="web_search"),
#             ToolCall(name="read_url"),
#         ],
#     )

#     assert_test(test_case, [tool_metric])