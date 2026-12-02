
import os

from dotenv import load_dotenv
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.models import GeminiModel

load_dotenv()

model = GeminiModel(
    model="gemini-3.8-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)


def test_test_relevancy():

    test_case = LLMTestCase(
        input="What is selenium",
        actual_output=(
            "Selenium is an automation testing tool "
            "used to automate web browsers."
        )
    )

    metric = AnswerRelevancyMetric(
        threshold=0.7,
        model=model
    )

    assert_test(test_case, [metric])
