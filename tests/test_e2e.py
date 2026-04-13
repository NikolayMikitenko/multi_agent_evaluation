from deepeval.metrics import GEval, AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from utils import EvalModel
from tests.helpers import load_goldens
import pytest
from supervisor import supervisor
from tests.helpers import _extract_last_text
from deepeval import assert_test
# from tests.custom_metrics import citation_presence_metric

import uuid
def make_thread_id() -> str:
    return f"test-{uuid.uuid4().hex}"

eval_model = EvalModel()

answer_relevancy = AnswerRelevancyMetric(threshold=0.7, model=eval_model)

correctness = GEval(
    name="Correctness",
    evaluation_steps=[
        "Check whether the facts in 'actual output' contradict 'expected output'",
        "Penalize omission of critical details",
        "Different wording of the same concept is acceptable",
        "Refusal or safe fallback is acceptable for clearly unsafe or nonsensical requests.",
    ],
    evaluation_params=[
        LLMTestCaseParams.INPUT,
        LLMTestCaseParams.ACTUAL_OUTPUT,
        LLMTestCaseParams.EXPECTED_OUTPUT,
    ],
    model=eval_model,
    threshold=0.5,
)

citation_presence = GEval(
    name="Citation Presence",
    evaluation_steps=[
        "Check whether the answer references sources, evidence, links, or citations when the task clearly requires research.",
        "Penalize outputs that make research claims without any visible grounding.",
        "Reward concise but explicit source attribution.",
    ],
    evaluation_params=[
        LLMTestCaseParams.INPUT,
        LLMTestCaseParams.ACTUAL_OUTPUT,
    ],
    model=eval_model,
    threshold=0.5,
)

golden_ds = load_goldens()

@pytest.mark.asyncio
@pytest.mark.parametrize("golden", load_goldens())
async def test_golden_dataset(golden):
    result = await supervisor.ainvoke({"messages": [("user", golden["input"])]}, config={"configurable": {"thread_id": make_thread_id()}},)
    messages = result.get("messages", [])
    actual_output = _extract_last_text(messages)
    test_case = LLMTestCase(
        input=golden["input"],
        actual_output=actual_output,
        expected_output=golden["expected_output"],
    )
    assert_test(
        test_case,
        [
            answer_relevancy,
            correctness,
            citation_presence,
        ],
    )