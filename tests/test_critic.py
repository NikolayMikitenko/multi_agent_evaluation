from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from utils import EvalModel
from deepeval import assert_test
from agents.critic import critic

eval_model = EvalModel()

critique_quality = GEval(
    name="Critique Quality",
    evaluation_steps=[
        "Check that the critique identifies specific issues, not vague complaints",
        "Check that revision_requests are actionable (researcher can act on them)",
        "If verdict is APPROVE, gaps list should be empty or contain only minor items",
        "If verdict is REVISE, there must be at least one revision_request",
    ],
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    model=eval_model,
    threshold=0.7,
)

def test_critique_revise():
    findings = '''
    Findings:
    - Naive RAG is better.
    - Sentence-window retrieval exists.
    Sources: blog post, maybe another article.
    '''
    result = critic.invoke({"messages": [("user", findings)]})
    actual_output = result.get("structured_response").model_dump_json(indent=2, ensure_ascii=False)
    test_case = LLMTestCase(
        input=findings,
        actual_output=actual_output,
    )
    assert_test(test_case, [critique_quality])

def test_critique_approve():
    findings = '''
    Findings:
    - Naive RAG uses fixed-size chunk retrieval and is easy to implement.
    - Sentence-window retrieval augments local sentence context and often improves coherence.
    - Parent-child retrieval uses small child chunks for matching and larger parent chunks for context.
    Sources:
    - official framework docs
    - technical blog post comparing retrieval strategies
    '''
    result = critic.invoke({"messages": [("user", findings)]})
    actual_output = result.get("structured_response").model_dump_json(indent=2, ensure_ascii=False)
    test_case = LLMTestCase(
        input=findings,
        actual_output=actual_output,
    )
    assert_test(test_case, [critique_quality])