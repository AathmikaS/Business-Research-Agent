
from guardrails import Guardrails, GuardrailError

print("\n========== GUARDRAIL DEMO ==========\n")

# DEMO 1: STEP LIMIT
print("DEMO 1: STEP LIMIT")

g1 = Guardrails(max_steps=2)

try:
    g1.check_step()
    g1.check_step()
    g1.check_step()

except GuardrailError as e:
    print("SUCCESS:", e)


# DEMO 2: ALLOWED TOOL LIST
print("\nDEMO 2: ALLOWED TOOL LIST")

g2 = Guardrails(
    allowed_tools=["tavily_search"]
)

try:
    g2.check_tool("tavily_search")
    g2.check_tool("delete_database")

except GuardrailError as e:
    print("SUCCESS:", e)


# DEMO 3: COST CAP
print("\nDEMO 3: COST CAP")

g3 = Guardrails(cost_cap_usd=0.05)

try:
    g3.check_cost(0.03)
    g3.check_cost(0.03)

except GuardrailError as e:
    print("SUCCESS:", e)


# DEMO 4: HUMAN APPROVAL
print("\nDEMO 4: HUMAN APPROVAL")

g4 = Guardrails()

try:
    g4.require_approval(
        action="publish",
        content="My Business Research Report"
    )

except GuardrailError as e:
    print("SUCCESS:", e)


print("\n========== DEMO COMPLETED ==========")
