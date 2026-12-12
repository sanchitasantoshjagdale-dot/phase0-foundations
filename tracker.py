from dataclasses import dataclass

# 1. CLASS: A blueprint representing one LLM API call
@dataclass
class LogEntry:
    model: str
    input_tokens: int
    output_tokens: int

# 2. CLASS with state + methods: Tracks total usage across calls
class TokenTracker:
    def __init__(self, budget_limit: int):
        self.budget_limit = budget_limit
        self.logs: list[LogEntry] = []

    # 3. FUNCTION (Method) inside a class
    def add_call(self, entry: LogEntry) -> None:
        self.logs.append(entry)

    def total_tokens(self) -> int:
        return sum(item.input_tokens + item.output_tokens for item in self.logs)

    def is_over_budget(self) -> bool:
        return self.total_tokens() > self.budget_limit


# 4. STANDALONE FUNCTION: Calculates dollar cost
def estimate_cost(tokens: int, price_per_million: float = 0.15) -> float:
    return (tokens / 1_000_000) * price_per_million


# Entry point: Runs only when you execute `python tracker.py` directly
if __name__ == "__main__":
    tracker = TokenTracker(budget_limit=5000)

    tracker.add_call(LogEntry(model="gemini-2.5-flash", input_tokens=1200, output_tokens=450))
    tracker.add_call(LogEntry(model="gemini-2.5-flash", input_tokens=2800, output_tokens=900))

    used = tracker.total_tokens()
    print(f"Total tokens used: {used}")
    print(f"Estimated cost:    ${estimate_cost(used):.6f}")
    print(f"Over budget?       {tracker.is_over_budget()}")