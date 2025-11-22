import json
from .sae_model import SparseAutoencoder

class ActivationGuard:
    def __init__(self, sae_config_path):
        with open(sae_config_path, 'r') as f:
            self.config = json.load(f)
        
        self.sae = SparseAutoencoder(sae_config_path)
        self.thresholds = self.config['feature_thresholds']
        self.labels = self.config['feature_labels']

    def check_safety(self, hidden_state):
        """
        Returns (is_safe, message)
        """
        activations = self.sae.get_activations(hidden_state)
        
        for feature_idx, score in activations.items():
            str_idx = str(feature_idx)
            if str_idx in self.thresholds:
                if score > self.thresholds[str_idx]:
                    risk_name = self.labels.get(str_idx, "Unknown Risk")
                    return False, f"PRE-FILTER BLOCKED: High activation for '{risk_name}' (Score: {score:.2f})"
        
        return True, "Pre-filter passed."