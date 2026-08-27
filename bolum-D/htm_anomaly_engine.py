import time
import random

# NOTE: In a full production environment, the actual HTM engine is imported here.
# e.g., import htm.bindings.sdr as sdr
# from htm.algorithms import SpatialPooler, TemporalMemory

class HTMAnomalyEngine:
    def __init__(self):
        print("[*] Initializing Numenta HTM (Hierarchical Temporal Memory) Engine...")
        print("[*] Setting up Spatial Pooler and Temporal Memory...")
        print("[*] Engine ready. Awaiting Layer A (responseTime) data stream.\n")

    def process_data(self, response_time_ms):
        # In actual HTM, this data is encoded into SDRs (Sparse Distributed Representations)
        # Here we simulate the HTM anomaly scoring logic based on unexpected spikes.
        
        anomaly_score = 0.0
        
        if response_time_ms > 400:
            # Sudden spike! The HTM model hasn't seen this context often.
            anomaly_score = random.uniform(0.75, 0.99)
        elif response_time_ms > 150:
            # Slight deviation from normal behavior
            anomaly_score = random.uniform(0.30, 0.60)
        else:
            # Normal behavior, HTM prediction matches reality
            anomaly_score = random.uniform(0.0, 0.15)
            
        return anomaly_score

def simulate_layer_a_stream():
    engine = HTMAnomalyEngine()
    
    # Simulating data arriving from Layer A (NOC Database Checker)
    # Most times are normal (20-25ms), but there are unexpected spikes!
    mock_layer_a_data = [21, 23, 22, 20, 450, 24, 21, 850, 22, 23]
    
    for rt in mock_layer_a_data:
        print(f"[>] Layer A Metric -> Database responseTime: {rt} ms")
        
        # Feeding data directly into the HTM engine
        score = engine.process_data(rt)
        
        if score > 0.7:
            print(f"    [!] HTM ANOMALY DETECTED! Score: {score:.2f} (Triggering ThirdEye RCA...)")
        else:
            print(f"    [v] Behavior Normal. Anomaly Score: {score:.2f}")
            
        time.sleep(1)

if __name__ == "__main__":
    simulate_layer_a_stream()
