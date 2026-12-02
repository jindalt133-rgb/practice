from deepeval.test_case import LLMTestCase

test_case= LLMTestCase(
    input="What is selenium",
    actual_output= "Selenium is an automation testing tool used to automate web browsers.",
    expected_output= "Selenium is a tool used for automating web browser interactions."
)

print(f"Input: {test_case.input} \n Actual Output: {test_case.actual_output} \n Expected Output : {test_case.expected_output} ")