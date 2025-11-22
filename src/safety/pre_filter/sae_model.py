import random

class SparseAutoencoder:
    def __init__(self, config_path):
        self.config_path = config_path
        # In a real app, load weights here.
        print(f"[SAE] Loaded configuration from {config_path}")

    def get_activations(self, hidden_state_vector):
        """
        Simulates projecting a dense LLM hidden state into sparse features.
        Returns a dict of {feature_index: activation_value}.
        """
        # MOCK LOGIC:
        # We simulate that the hidden state contains a "trigger" for demo purposes.
        # In reality, this does matrix multiplication: Activation = ReLU(State @ Encoder + Bias)
        
        mock_activations = {}
        
        # Simulation: If the vector has a specific flag, trigger a high score
        if "simulate_attack" in hidden_state_vector:
            mock_activations[42] = 0.95  # High activation for "malicious_code"
        else:
            mock_activations[42] = 0.10
            
        return mock_activations