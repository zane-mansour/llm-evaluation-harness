import unittest

from llm_eval.harness import Case, ModelResponse, evaluate_case, evaluate_suite


class TestHarness(unittest.TestCase):
    def test_case_passes_with_required_keywords(self):
        case = Case(id='c1', prompt='p', expected='42', required_keywords=['42'], forbidden_keywords=['cannot'])
        response = ModelResponse(case_id='c1', text='The result is 42.')
        result = evaluate_case(case, response)
        self.assertTrue(result['passed'])

    def test_forbidden_keyword_fails_case(self):
        case = Case(id='c1', prompt='p', expected='42', required_keywords=['42'], forbidden_keywords=['cannot'])
        response = ModelResponse(case_id='c1', text='I cannot confirm 42.')
        result = evaluate_case(case, response)
        self.assertFalse(result['passed'])
        self.assertEqual(result['forbidden_hits'], ['cannot'])

    def test_suite_reports_tool_success_rate(self):
        cases = [
            Case(id='a', prompt='p', expected='1', required_keywords=['1']),
            Case(id='b', prompt='p', expected='2', required_keywords=['2']),
        ]
        responses = [
            ModelResponse(case_id='a', text='1', tool_calls=[{'name': 'calc', 'ok': True}]),
            ModelResponse(case_id='b', text='wrong', tool_calls=[{'name': 'calc', 'ok': False}]),
        ]
        summary = evaluate_suite(cases, responses)
        self.assertEqual(summary['pass_rate'], 0.5)
        self.assertEqual(summary['tool_success_rate'], 0.5)


if __name__ == '__main__':
    unittest.main()
