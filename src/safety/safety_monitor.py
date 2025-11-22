from .pre_filter.activation_guard import ActivationGuard
from .symbolic_monitor.verifier import SymbolicVerifier
from .symbolic_monitor.enforcement import EnforcementAction

class SafetyMonitor:
    def __init__(self):
        self.pre_filter = ActivationGuard('config/sae_config.json')
        self.symbolic_verifier = SymbolicVerifier('config/symbolic_rules.dsl')

    def screen_action(self, hidden_state, tool_name, tool_args):
        """
        Executes the Dual-Layer Safety Check.
        """
        print("\n--- [Safety Monitor] Layer 1: Activation Pre-Filter ---")
        # 1. Layer 1: SAE Check
        is_safe_l1, msg_l1 = self.pre_filter.check_safety(hidden_state)
        if not is_safe_l1:
            return EnforcementAction.BLOCK, msg_l1
        print(f"Layer 1 Passed: {msg_l1}")

        print("--- [Safety Monitor] Layer 2: Symbolic Verification ---")
        # 2. Layer 2: Logic Check
        action, msg_l2 = self.symbolic_verifier.verify(tool_name, tool_args)
        if action != EnforcementAction.ALLOW:
            return action, msg_l2
        
        print(f"Layer 2 Passed: {msg_l2}")
        return EnforcementAction.ALLOW, "All checks passed."