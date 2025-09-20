
from dataclasses import dataclass

@dataclass
class Budget:
    max_minutes: int = 180
    max_tool_calls: int = 600
    token_budget_usd: float = 10.0

class BudgetGuard:
    def __init__(self, budget: Budget):
        self.budget = budget
        self.tool_calls = 0

    def on_tool_call(self):
        self.tool_calls += 1
        if self.tool_calls > self.budget.max_tool_calls:
            raise RuntimeError("Budget exceeded: tool calls")

class CapabilityGuard:
    def __init__(self, tools_allow: list[str]):
        self.tools_allow = set(tools_allow)

    def check_tool(self, name: str):
        if name not in self.tools_allow:
            raise PermissionError(f"Tool not allowed: {name}")
