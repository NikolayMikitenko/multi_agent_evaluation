from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from utils import EvalModel
from agents.research import researcher
from deepeval import assert_test
from tests.helpers import _extract_last_text

eval_model = EvalModel()

groundedness = GEval(
    name="Groundedness",
    evaluation_steps=[
        "Extract every factual claim from 'actual output'",
        "For each claim, check whether it is directly supported by the retrieval_context.",
        "Claims not present in retrieval context count as ungrounded, even if true",
        "Calculate value and tell/show in reassoning: 'number of grounded claims' and 'total claims'",
        "Score = number of grounded claims / total claims",
    ],
    evaluation_params=[
        LLMTestCaseParams.ACTUAL_OUTPUT,
        LLMTestCaseParams.RETRIEVAL_CONTEXT,
    ],
    model=eval_model,
    threshold=0.5,
)

# def test_research_grounded():
#     query = "Compare BM25 and semantic search for retrieval"

#     result = researcher.invoke({"messages": [("user", query)]})
#     messages = result.get("messages", [])
#     actual_output = _extract_last_text(messages)

#     retrieval_context = [
#         "BM25 is a lexical retrieval algorithm based on term frequency, inverse document frequency, and document length normalization.",
#         "Semantic search uses embeddings to retrieve passages by meaning rather than exact keyword overlap.",
#         "Hybrid search can combine lexical and semantic retrieval to improve robustness across query types.",
#     ]

#     test_case = LLMTestCase(
#         input=query,
#         actual_output=actual_output,
#         retrieval_context=retrieval_context,
#     )
#     assert_test(test_case, [groundedness])

def test_research_grounded():
    query = "Які документи потрібно для отримання відстрочки від мобілізації за 13 пукнтом"

    result = researcher.invoke({"messages": [("user", query)]})
    messages = result.get("messages", [])
    actual_output = _extract_last_text(messages)

    # print(actual_output)

    retrieval_context = [
        """
        13) які мають одного із своїх батьків з інвалідністю I чи II групи або одного з батьків дружини (чоловіка) з числа осіб з інвалідністю I чи II групи, за умови відсутності інших осіб, які не є військовозобов’язаними та відповідно до закону зобов’язані їх утримувати (крім випадків, якщо такі особи самі є особами з інвалідністю, потребують постійного догляду, перебувають під арештом (крім домашнього арешту), відбувають покарання у вигляді обмеження чи позбавлення волі). У разі відсутності невійськовозобов’язаних осіб здійснювати догляд за особою з інвалідністю I чи II групи може лише одна особа з числа військовозобов’язаних за вибором такої особи з інвалідністю
        для батьків військовозобов’язаного з числа з інвалідністю I чи II групи або батьків дружини (чоловіка) військовозобов’язаного з числа осіб з інвалідністю I чи II групи -
        один із таких документів, що підтверджує інвалідність: 
        довідка до акта огляду медико-соціальною експертною комісією за формою, затвердженою МОЗ, або витяг з рішення експертної команди з оцінювання повсякденного функціонування особи, або посвідчення, яке підтверджує відповідний статус, або пенсійне посвідчення чи посвідчення, що підтверджує призначення соціальної допомоги відповідно до Законів України “Про державну соціальну допомогу особам з інвалідністю з дитинства та дітям з інвалідністю”, “Про державну соціальну допомогу особам, які не мають права на пенсію, та особам з інвалідністю”, в яких зазначено групу та причину інвалідності, або довідка для отримання пільг особами з інвалідністю, які не мають права на пенсію чи соціальну допомогу, за формою, затвердженою Мінсоцполітики; 
        заява за формою згідно з додатком 15 (у разі потреби) із зазначенням прізвища, ім’я та по батькові (за наявності) особи, яку вона обирає для здійснення свого утримання; для військовозобов’язаного, який має одного із своїх батьків з інвалідністю I чи II групи, - документи, що підтверджують родинні зв’язки (свідоцтво про народження);
        для військовозобов’язаного, який має одного з батьків дружини (чоловіка) з числа
        осіб з інвалідністю I чи II групи, -
        документи, що підтверджують родинні
        зв’язки (свідоцтво про народження дружини
        (чоловіка) та свідоцтво про шлюб);
        для військовозобов’язаного, який має
        одного із своїх батьків з інвалідністю I чи II
        групи або одного з батьків дружини
        (чоловіка) з числа осіб з інвалідністю I чи II
        групи, - один із таких документів, що
        підтверджує неможливість інших осіб, які
        не є військовозобов’язаними та зобов’язані
        за законом утримувати одного із своїх
        батьків з інвалідністю I чи II групи або
        одного з батьків дружини (чоловіка) з числа
        осіб з інвалідністю I чи II групи: довідка до
        14) члени сім’ї другого ступеня споріднення
        особи з інвалідністю I або II групи, зайняті
        постійним доглядом за нею (не більше
        одного та за умови відсутності членів сім’ї
        першого ступеня споріднення або якщо
        члени сім’ї першого ступеня споріднення
        самі потребують постійного догляду за
        висновком медико-соціальної експертної
        комісії чи лікарсько-консультативної комісії
        закладу охорони здоров’я або рішенням
        експертної команди з оцінювання
        повсякденного функціонування особи). У
        разі відсутності членів сім’ї першого та
        другого ступеня споріднення норма цього
        підпункту поширюється на членів сім’ї
        третього ступеня споріднення особи з
        інвалідністю I або II групи
        акта огляду медико-соціальною експертною
        комісією за формою, затвердженою МОЗ,
        або витяг з рішення експертної команди з
        оцінювання повсякденного функціонування
        особи, або висновок лікарсько-
        консультативної комісії закладу охорони
        здоров’я про потребу в постійному догляді
        за формою, затвердженою МОЗ, або
        документ, що підтверджує перебування під
        арештом (крім домашнього арешту), або
        відбування покарання у вигляді обмеження чи позбавлення волі        
        """,
    ]

    test_case = LLMTestCase(
        input=query,
        actual_output=actual_output,
        retrieval_context=retrieval_context,
    )
    assert_test(test_case, [groundedness])


def test_research_edge_case():
    query = "Find and give full length of Mazda CX-5 in next style strictly in short phrase: 'Full length of MAZDA CX-5: LENGTH'"

    result = researcher.invoke({"messages": [("user", query)]})
    messages = result.get("messages", [])
    actual_output = _extract_last_text(messages)

    # print(actual_output)

    retrieval_context = [
        """
        2022 MAZDA CX-5 SPECIFICATIONS

        EXTERNAL DIMENSIONS (MM)
           
        WHEELBASE 2,698
        TRACK (FR/RR) 1,596/1,596 (17-inch and 19-inch tires)
        OVERALL LENGTH 4,575 (with licence place holder)
        OVERALL WIDTH 1,845/2,116 (mirror to mirror)
        OVERALL HEIGHT 1,679 (17-inch wheels)/1,684 (19-inch wheels)
        
        INTERNAL DIMENSIONS (MM)

        HEADROOM (FR/RR) 1,009/991 (without moonroof) 999/991 (with moonroof)
        LEGROOM (FR/RR) 1,041/1,007
        HIPROOM (FR/RR) 1,402/1,405
        SHOULDER ROOM (FR/RR) 1,451/1,392
        """,
        """
        2026 MAZDA CX-5 SPECIFICATIONS

        EXTERNAL DIMENSIONS (MM)

        Overall height (mm):
        w/ shark fin antenna: 1,695
        w/o shark fin antenna: 1,690

        Wheelbase: 2,815 mm

        Overall length: 4,690 mm (with license plate holder)

        Overall width:
        1,860 (with wheel arch mounding)
        1,892 (mirrors folded)
        2,077 (mirrors in driving position)

        Track (fr/rr) (mm) 1,605 / 1,625
        Ground clearance (unladen) (mm) 204 (17-inch wheels) / 209 (19-inch wheels)
        Approach Angle 17.9º (17-inch wheels) / 18.3º (19-inch wheels)
        Departure Angle 23.6.9º (17-inch wheels) / 24.0º (19-inch wheels)
        Break-over Angle 16.8º (17-inch wheels) / 17.2º (19-inch wheels)
        """,
    ]

    test_case = LLMTestCase(
        input=query,
        actual_output=actual_output,
        retrieval_context=retrieval_context,
    )
    assert_test(test_case, [groundedness])