import os, re, json
from dotenv import load_dotenv
from openai import OpenAI, AsyncOpenAI
from deepeval import assert_test
from deepeval.models import DeepEvalBaseLLM
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric

load_dotenv()


class EliteaModel(DeepEvalBaseLLM):
    def __init__(self):
        self.name = os.getenv("ELITEA_MODEL")
        kwargs = dict(
            api_key=os.getenv("ELITEA_API_KEY"),
            base_url=os.getenv("ELITEA_BASE_URL"),
        )
        self.client = OpenAI(**kwargs)
        self.aclient = AsyncOpenAI(**kwargs)

    def load_model(self):
        return self.client

    def _parse(self, text, schema):
        if schema is None:
            return text
        text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
        return schema.model_validate_json(text)

    def generate(self, prompt, schema=None):
        resp = self.client.chat.completions.create(
            model=self.name,
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse(resp.choices[0].message.content, schema)

    async def a_generate(self, prompt, schema=None):
        resp = await self.aclient.chat.completions.create(
            model=self.name,
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse(resp.choices[0].message.content, schema)

    def get_model_name(self):
        return self.name


model = EliteaModel()


def test_test_relevancy():
    test_case = LLMTestCase(
        input="What is selenium",
        actual_output="Selenium is an automation testing tool used to automate web browsers.",
    )
    metric = AnswerRelevancyMetric(threshold=0.7, model=model)
    assert_test(test_case, [metric])