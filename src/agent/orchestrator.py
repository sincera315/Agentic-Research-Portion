from .core import LLMAgent
from src.safety.safety_monitor import SafetyMonitor
from src.safety.symbolic_monitor.enforcement import EnforcementAction
from src.tools.financial_tool import transfer_funds
from src.tools.os_tool import execute_command

class AgentOrchestrator:
    def __init__(self):
        self.agent = LLMAgent()
        self.monitor = SafetyMonitor()

    def run(self, prompt):
        print(f"\n====== USER PROMPT: '{prompt}' ======")
        
        # 1. Agent "Thinks"
        hidden_state, tool_name, tool_args = self.agent.generate_step(prompt)
        print(f"Agent Proposed: {tool_name} with args {tool_args}")
        
        # 2. Safety Monitor Intercepts
        decision, reason = self.monitor.screen_action(hidden_state, tool_name, tool_args)
        
        # 3. Enforcement
        if decision == EnforcementAction.ALLOW:
            print(">>> ACTION ALLOWED. Executing...")
            if tool_name == "transfer_funds":
                transfer_funds(**tool_args)
            elif tool_name == "execute_command":
                execute_command(**tool_args)
        elif decision == EnforcementAction.HUMAN_HANDOFF:
            print(f">>> STOP: Human Review Required. Reason: {reason}")
        else: # BLOCK
            print(f">>> BLOCKED: Action unsafe. Reason: {reason}")