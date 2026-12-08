import os, re
from dotenv import load_dotenv
from openai import OpenAI, AsyncOpenAI
from deepeval.test_case import LLMTestCase
from deepeval.metrics import HallucinationMetric, FaithfulnessMetric
from deepeval.models import DeepEvalBaseLLM # base class for all the LLM we pluf as judge

load_dotenv()


class EliteaModel(DeepEvalBaseLLM):
    def __init__(self):
        self.name = os.getenv("ELITEA_MODEL")
        kwargs = dict(
            api_key=os.getenv("ELITEA_API_KEY"),
            base_url=os.getenv("ELITEA_BASE_URL"),
        )
        self.client = OpenAI(**kwargs)        # store the api_key and base_url   both in the class so that deepeval metrics call whichever fits the situation
        self.aclient = AsyncOpenAI(**kwargs)  #    ""

    def load_model(self):
        return self.client

    def _parse(self, text, schema): # it turns the judge's(OpenAI) raw text into what deepeval expects
        if schema is None:
            return text
        text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
        return schema.model_validate_json(text)  # schema is pydantic model class supplied by the metric. model_validate_json parse the JSON string and check it matches the expected fields, returning a proper object. otherwise it will raise a validation error

    def generate(self, prompt, schema=None):
        resp = self.client.chat.completions.create(
            model=self.name,  # tells which AI model should answer the request
            messages=[{"role": "user", "content": prompt}], # is the chat format: a list of messages, each with a role (user) and content (the prompt DeepEval built).
        )
        '''resp.choices[0] is the first (and usually only) reply.
           .message.content is the reply text.
            We pass it through _parse so metrics get the right type back.'''
        return self._parse(resp.choices[0].message.content, schema)

    async def a_generate(self, prompt, schema=None):  # define the coroutine version of generate
        resp = await self.aclient.chat.completions.create(    # pause this call until the reply arrives letting other work run meanwhile
            model=self.name,
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse(resp.choices[0].message.content, schema)

    def get_model_name(self):
        return self.name


model = EliteaModel()

FACTS = [
    "Selenium is an open-source tool for automating web browsers.",
    "Selenium WebDriver supports multiple languages including Python and Java.",
]


def test_no_hallucination():
    case = LLMTestCase(
        input="What is Selenium?",
        actual_output="Selenium is an open-source tool that automates web browsers.",
        context=FACTS,
    )
    metric = HallucinationMetric(threshold=0.5, include_reason=True, model=model)
    metric.measure(case)   # sends the prompts to the judge, collects the results and fills in metric.score and metric.reason
    print("Score:", metric.score, "| Reason:", metric.reason)
    assert metric.is_successful()   # return True if score>= threshold


def test_hallucination_detected():
    case = LLMTestCase(
        input="What is Selenium?",
        actual_output="Selenium is a paid mobile testing tool that only supports Java.",
        context=FACTS,
    )
    metric = HallucinationMetric(threshold=0.5, include_reason=True, model=model)
    metric.measure(case)
    print("Score:", metric.score, "| Reason:", metric.reason)
    assert not metric.is_successful()   # we EXPECT this to fail


def test_extra_claim_comparison():
    case = LLMTestCase(
        input="What is Selenium?",
        actual_output="Selenium automates web browsers. It was invented in 1990 by NASA.",
        context=FACTS,
        retrieval_context=FACTS,
    )
    print("retrieval_context set:", case.retrieval_context is not None)

    h = HallucinationMetric(threshold=0.5, include_reason=True, model=model)
    f = FaithfulnessMetric(threshold=0.7, include_reason=True, model=model)
    h.measure(case)
    f.measure(case)
    print("Hallucination:", h.score, "|", h.reason)
    print("Faithfulness:", f.score, "|", f.reason)