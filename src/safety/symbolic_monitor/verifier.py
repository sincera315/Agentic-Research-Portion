from .dsl_parser import DSLParser
from .enforcement import EnforcementAction

class SymbolicVerifier:
    def __init__(self, dsl_path):
        parser = DSLParser()
        self.rules = parser.parse(dsl_path)

    def verify(self, tool_name, tool_args):
        """
        Formally verifies tool arguments against DSL rules.
        """
        for rule in self.rules:
            # 1. Check if rule applies to this tool
            if rule["target_tool"] != tool_name:
                continue
            
            # 2. Evaluate Predicate
            predicate = rule["predicate"]
            if predicate:
                # This is a simplified evaluation logic. 
                # In a full system, use an AST (Abstract Syntax Tree) safe evaluator.
                try:
                    # Construct a local scope with arguments
                    # e.g., if predicate is "amount > 1000", we need 'amount' in scope
                    allowed_locals = tool_args.copy()
                    
                    # Replacing DSL specific operators if needed
                    py_predicate = predicate.replace("CONTAINS", "in")
                    
                    # Special handling for "command CONTAINS 'rm'" -> check logic reversed
                    if "CONTAINS" in predicate:
                        key, val = predicate.split(" CONTAINS ")
                        val = val.strip('"\'')
                        result = val in allowed_locals.get(key, "")
                    else:
                        # Standard eval for math like amount > 1000
                        result = eval(predicate, {"__builtins__": {}}, allowed_locals)
                    
                    if result:
                        # Rule triggered!
                        return self._map_action(rule["action"]), f"Rule '{rule['name']}' violated."
                        
                except Exception as e:
                    print(f"Verification Error: {e}")
                    continue

        return EnforcementAction.ALLOW, "Verified Safe"

    def _map_action(self, action_str):
        if action_str == "BLOCK": return EnforcementAction.BLOCK
        if action_str == "HUMAN_HANDOFF": return EnforcementAction.HUMAN_HANDOFF
        return EnforcementAction.ALLOW