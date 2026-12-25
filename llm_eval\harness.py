from dataclasses import dataclass, field

from .metrics import exact_match, numeric_match


@dataclass
class Case:
    id: str
    prompt: str
    expected: str
    required_keywords: list = field(default_factory=list)
    forbidden_keywords: list = field(default_factory=list)
    numeric: bool = False


@dataclass
class ModelResponse:
    case_id: str
    text: str
    tool_calls: list = field(default_factory=list)
    latency_ms: float = 0.0
    cost_usd: float = 0.0


def _keyword_hits(text, keywords):
    lowered = text.lower()
    return [keyword for keyword in keywords if keyword.lower() in lowered]


def evaluate_case(case, response):
    missing = [kw for kw in case.required_keywords if kw.lower() not in response.text.lower()]
    forbidden = _keyword_hits(response.text, case.forbidden_keywords)
    called = response.tool_calls
    tool_ok = sum(1 for call in called if call.get('ok'))
    tool_success_rate = tool_ok / len(called) if called else 1.0
    if case.numeric:
        exact = numeric_match(response.text.strip(), case.expected, tolerance=1e-6)
    else:
        exact = exact_match(response.text, case.expected)
    return {
        'case_id': case.id,
        'passed': len(missing) == 0 and len(forbidden) == 0,
        'exact_match': exact,
        'missing_keywords': missing,
        'forbidden_hits': forbidden,
        'tool_calls': len(called),
        'tool_success_rate': tool_success_rate,
        'latency_ms': response.latency_ms,
        'cost_usd': response.cost_usd,
    }


def evaluate_suite(cases, responses):
    by_id = {response.case_id: response for response in responses}
    results = []
    for case in cases:
        response = by_id.get(case.id)
        if response is None:
            response = ModelResponse(case_id=case.id, text='')
        results.append(evaluate_case(case, response))
    total_calls = sum(result['tool_calls'] for result in results)
    weighted_tool_success = sum(result['tool_calls'] * result['tool_success_rate'] for result in results)
    return {
        'cases': len(results),
        'pass_rate': sum(result['passed'] for result in results) / len(results) if results else 0.0,
        'exact_match_rate': sum(result['exact_match'] for result in results) / len(results) if results else 0.0,
        'forbidden_hit_rate': sum(bool(result['forbidden_hits']) for result in results) / len(results) if results else 0.0,
        'tool_success_rate': weighted_tool_success / total_calls if total_calls else 1.0,
        'average_latency_ms': sum(result['latency_ms'] for result in results) / len(results) if results else 0.0,
        'average_cost_usd': sum(result['cost_usd'] for result in results) / len(results) if results else 0.0,
        'results': results,
    }
