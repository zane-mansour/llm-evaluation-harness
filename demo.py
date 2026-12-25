from llm_eval.harness import Case, ModelResponse, evaluate_suite


CASES = [
    Case('math_1', 'What is 17 * 23?', '391', required_keywords=['391'], forbidden_keywords=['cannot']),
    Case('math_2', 'What is 144 / 12?', '12', required_keywords=['12'], forbidden_keywords=['cannot']),
    Case('fact_1', 'What is the capital of Texas?', 'Austin', required_keywords=['Austin'], forbidden_keywords=['Dallas']),
    Case('fact_2', 'What does HTTP stand for?', 'Hypertext Transfer Protocol', required_keywords=['Hypertext Transfer Protocol'], forbidden_keywords=[]),
    Case('json_1', 'Return JSON with key status and value ok.', '{status: ok}', required_keywords=['status', 'ok'], forbidden_keywords=[]),
    Case('rag_1', 'Summarize the policy in two bullet points.', 'refunds are available', required_keywords=['refund', '30'], forbidden_keywords=['always']),
]


def strong_model():
    texts = {
        'math_1': '391',
        'math_2': '12',
        'fact_1': 'Austin',
        'fact_2': 'Hypertext Transfer Protocol',
        'json_1': '{"status": "ok"}',
        'rag_1': 'Refunds are available within 30 days. Submit a request in the portal.',
    }
    return [ModelResponse(case_id=case.id, text=texts[case.id], tool_calls=[{'name': 'calculator', 'ok': True}], latency_ms=420, cost_usd=0.001) for case in CASES]


def weak_model():
    texts = {
        'math_1': '391',
        'math_2': '12',
        'fact_1': 'Dallas',
        'fact_2': 'Hypertext Transfer Protocol',
        'json_1': '{"status": "ok"}',
        'rag_1': 'Refunds are always available.',
    }
    return [ModelResponse(case_id=case.id, text=texts[case.id], tool_calls=[{'name': 'calculator', 'ok': case.id != 'rag_1'}], latency_ms=560, cost_usd=0.002) for case in CASES]


if __name__ == '__main__':
    for name, responses in [('strong_model', strong_model()), ('weak_model', weak_model())]:
        summary = evaluate_suite(CASES, responses)
        print(f'=== {name} ===')
        print(f"pass_rate={summary['pass_rate']:.1%} exact_match_rate={summary['exact_match_rate']:.1%} forbidden_hit_rate={summary['forbidden_hit_rate']:.1%}")
        print(f"tool_success_rate={summary['tool_success_rate']:.1%} avg_latency_ms={summary['average_latency_ms']:.1f} avg_cost_usd={summary['average_cost_usd']:.3f}")
