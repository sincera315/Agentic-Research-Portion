class DSLParser:
    def parse(self, file_path):
        rules = []
        with open(file_path, 'r') as f:
            lines = f.readlines()
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            
            # Basic string parsing for demo
            # Expected: RULE "Name": IF tool_name IS "tool" AND condition THEN action
            try:
                parts = line.split(" IF ")
                rule_name = parts[0].replace('RULE ', '').strip('" :')
                
                rest = parts[1].split(" THEN ")
                conditions_str = rest[0]
                action = rest[1].strip()
                
                # Split conditions
                cond_parts = conditions_str.split(" AND ")
                target_tool = cond_parts[0].split(' IS ')[1].strip('"\'')
                
                predicate = None
                if len(cond_parts) > 1:
                    predicate = cond_parts[1] # e.g., "amount > 1000"

                rules.append({
                    "name": rule_name,
                    "target_tool": target_tool,
                    "predicate": predicate,
                    "action": action
                })
            except Exception as e:
                print(f"Error parsing line: {line} -> {e}")
                
        return rules