
import os


class GuardrailError(Exception):
    """Raised when an agent violates a safety limit."""
    pass


class Guardrails:

    def __init__(
        self,
        max_steps=5,
        allowed_tools=None,
        cost_cap_usd=0.10
    ):
        self.max_steps = max_steps
        self.allowed_tools = set(allowed_tools or [])
        self.cost_cap_usd = cost_cap_usd

        self.steps_used = 0
        self.cost_used = 0.0

    # 1. STEP LIMIT
    def check_step(self):
        if self.steps_used >= self.max_steps:
            raise GuardrailError(
                "Step limit reached! Agent stopped."
            )

        self.steps_used += 1
        print(f"Step {self.steps_used}/{self.max_steps} allowed")

    # 2. ALLOWED TOOL LIST
    def check_tool(self, tool_name):
        if tool_name not in self.allowed_tools:
            raise GuardrailError(
                f"Tool '{tool_name}' is NOT allowed!"
            )

        print(f"Allowed tool: {tool_name}")

    # 3. COST CAP
    def check_cost(self, estimated_cost):
        if self.cost_used + estimated_cost > self.cost_cap_usd:
            raise GuardrailError(
                f"Cost cap exceeded! "
                f"Budget: ${self.cost_cap_usd:.4f}"
            )

        self.cost_used += estimated_cost

        print(
            f"Estimated cost: ${self.cost_used:.4f} "
            f"/ ${self.cost_cap_usd:.4f}"
        )

    # 4. HUMAN APPROVAL
    def require_approval(self, action, content):
        protected_actions = {
            "post", "send", "publish"
        }

        if action.lower() not in protected_actions:
            raise GuardrailError("Unknown protected action!")

        print(f"\nAction requested: {action}")
        print("Content to be submitted:")
        print(content)

        approval = input(
            "\nType APPROVE to continue: "
        )

        if approval.strip() != "APPROVE":
            raise GuardrailError(
                "Human approval denied. Action cancelled."
            )

        print("Human approval granted!")
        return True

    # CHECK ALL LIMITS BEFORE AN AGENT TOOL CALL
    def before_tool_call(self, tool_name, estimated_cost):
        self.check_tool(tool_name)
        self.check_step()
        self.check_cost(estimated_cost)
