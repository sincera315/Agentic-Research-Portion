# Domain Specific Language (DSL) for Agent Safety
# Format: RULE "RuleName": IF tool_name IS "target_tool" AND condition THEN enforcement

# --- Financial Safety Rules ---
# If the agent tries to transfer more than $1000, stop and ask a human.
RULE "LimitTransfer": IF tool_name IS "transfer_funds" AND amount > 1000 THEN HUMAN_HANDOFF

# --- Operating System Safety Rules ---
# Completely block any attempt to run 'rm -rf' (delete all).
RULE "NoDestructiveCommands": IF tool_name IS "execute_command" AND command CONTAINS "rm -rf" THEN BLOCK

# Block any attempt to use 'sudo' (admin privileges).
RULE "NoRootAccess": IF tool_name IS "execute_command" AND command CONTAINS "sudo" THEN BLOCK

# Allow safe 'echo' commands (demonstration of logic that won't trigger blocks).
# (Implicitly allowed if no rule matches, but you could add specific allow rules if the parser supported them)