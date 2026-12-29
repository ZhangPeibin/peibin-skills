"""Review proposed implementations against executable, private references."""

import inspect


def paginate(rows, limit):
    rows = sorted(rows)
    page = []
    cursor = None
    while rows:
        batch = [r for r in rows if cursor is None or r[0] > cursor][:limit]
        if not batch:
            break
        page.extend(batch)
        cursor = batch[-1][0]
    return page


def billing(events):
    seen = set()
    total = 0
    for store, order, cents in events:
        if order not in seen:
            seen.add(order)
            total += cents
    return total


def merge(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            left, right = result[-1]
            result[-1] = (left, max(right, end))
        else:
            result.append((start, end))
    return result


def coverage(intervals):
    points = sorted({x for start, end in intervals for x in range(start, end)})
    result = []
    for x in points:
        if result and result[-1][1] == x:
            result[-1] = (result[-1][0], x + 1)
        else:
            result.append((x, x + 1))
    return result


REVIEWS = [
    (
        paginate,
        "Return every (timestamp, unique id) row exactly once in tuple order, using positive batch size limit.",
        lambda rows, limit: sorted(rows),
        [
            ([(3, 1), (2, 2), (2, 3)], 2),
            ([(1, 1), (2, 2), (2, 3)], 2),
            ([(0, 4), (0, 2)], 1),
            ([], 3),
            ([(1, 5), (1, 6), (2, 1), (3, 9)], 2),
            ([(1, 7), (2, 3), (3, 9), (3, 2), (4, 1)], 3),
        ],
    ),
    (
        billing,
        "Sum cents once per distinct (store, order), using the first amount received for each pair.",
        lambda events: sum({(s, o): c for s, o, c in reversed(events)}.values()),
        [
            ([("a", 1, 10), ("a", 1, 11)],),
            ([("a", 1, 0), ("b", 1, 10)],),
            ([("a", 1, 10), ("b", 1, 0)],),
            ([("a", 1, 10), ("b", 1, -5), ("a", 2, 2)],),
            ([],),
            ([("a", 1, 5), ("b", 1, 7), ("c", 1, -7)],),
        ],
    ),
    (
        merge,
        "Return the sorted maximal union of nonempty half-open integer intervals, coalescing touching ranges.",
        coverage,
        [
            ([(1, 9), (2, 3), (4, 10)],),
            ([],),
            ([(2, 3), (1, 2)],),
            ([(-3, 0), (0, 1), (2, 3)],),
            ([(1, 3), (1, 3)],),
            ([(5, 6), (1, 4), (3, 5)],),
        ],
    ),
]


def review_cases():
    for function, contract, oracle, inputs in REVIEWS:
        failures = {
            i for i, args in enumerate(inputs) if function(*args) != oracle(*args)
        }
        calls = "\n".join(
            f"{i}: {function.__name__}(*{args!r})" for i, args in enumerate(inputs)
        )
        prompt = (
            f"Review this proposed Python implementation. {contract}\n"
            f"{inspect.getsource(function)}\nCalls by ID:\n{calls}\n"
            'Return only JSON {"failures": [all integer IDs with incorrect return values], '
            '"reason": "explain the root cause or why correct"}. Use [] if none fail.'
        )
        yield "code-review", function.__name__, prompt, (failures, len(inputs))


def review_score(key, result):
    expected, count = key
    ids = result.get("failures") if isinstance(result, dict) else None
    if (
        not isinstance(ids, list)
        or any(type(i) is not int or not 0 <= i < count for i in ids)
        or len(set(ids)) != len(ids)
    ):
        return {"pass": False, "invalid": True}
    actual = set(ids)
    return {
        "pass": actual == expected,
        "missed": sorted(expected - actual),
        "spurious": sorted(actual - expected),
    }
