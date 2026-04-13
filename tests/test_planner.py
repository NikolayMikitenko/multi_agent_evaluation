from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from utils import EvalModel
import pytest
from deepeval import assert_test
from tests.helpers import load_goldens
from agents.planner import planner

eval_model = EvalModel()

plan_quality = GEval(
    name="Plan Quality",
    evaluation_steps=[
        "Check that the plan contains specific search queries (not vague)",
        "Check that sources_to_check includes relevant sources for the topic",
        "Check that the output_format matches what the user asked for",
        "Check that the plan is proportional to the task complexity and not over-expanded for a simple request.",
    ],
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    model=eval_model,
    threshold=0.7
)

golden_ds = load_goldens()
golden_ds = golden_ds[:4]

@pytest.mark.parametrize("golden", golden_ds[:4])
def test_planner_quality(golden):
    result = planner.invoke({"messages": [("user", golden["input"])]})
    actual_output = result.get("structured_response").model_dump_json(indent=2, ensure_ascii=False)
    test_case = LLMTestCase(
        input=golden["input"],
        actual_output=actual_output,
    )
    assert_test(test_case, [plan_quality])

def test_planner_has_queries():
    result = planner.invoke({"messages": [("user", "Compare naive RAG vs sentence-window retrieval")]})
    actual_output = result.get("structured_response").model_dump_json(indent=2, ensure_ascii=False)
    test_case = LLMTestCase(
        input="Compare naive RAG vs sentence-window retrieval",
        actual_output=actual_output,
    )
    assert_test(test_case, [plan_quality])