import time
from rag_engine import ask_question


test_cases = [
    {
        "question": "How many annual leave days do I get?",
        "expected": ["24"],
        "page": 1,
        "status": "success"
    },
    {
        "question": "How many sick leave days do I get?",
        "expected": ["12"],
        "page": 1,
        "status": "success"
    },
    {
        "question": "What is the training allowance?",
        "expected": ["15000"],
        "page": 2,
        "status": "success"
    },
    {
        "question": "Can I work remotely?",
        "expected": ["2", "approval"],
        "page": 2,
        "status": "success"
    },
    {
        "question": "Who is the CEO?",
        "expected": ["sufficient information is unavailable"],
        "page": None,
        "status": "no_information"
    },
    {
        "question": "What is the capital of India?",
        "expected": ["sufficient information is unavailable"],
        "page": None,
        "status": "no_information"
    }
]


passed = 0

for test in test_cases:

    start_time = time.perf_counter()

    result = ask_question(test["question"])

    latency = time.perf_counter() - start_time

    answer = result["answer"].lower().replace(",", "")

    answer_correct = all(
        keyword in answer
        for keyword in test["expected"]
    )

    if test["page"] is None:
        source_correct = not result["sources"]
    else:
        source_correct = test["page"] in result["sources"]

    status_correct = result["status"] == test["status"]

    if answer_correct and source_correct and status_correct:
        outcome = "PASS"
        passed += 1
    else:
        outcome = "FAIL"

    print("Question:", test["question"])
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])
    print("Latency:", round(latency, 2), "seconds")
    print("Result:", outcome)
    print("-" * 60)


accuracy = (passed / len(test_cases)) * 100

print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
print("Test pass rate:", round(accuracy, 2), "%")