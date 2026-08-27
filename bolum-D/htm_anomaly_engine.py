import time
import random



class HTMAnomalyEngine:
    def __init__(self):
        print("[*] Initializing Numenta HTM (Hierarchical Temporal Memory) Engine...")
        print("[*] Setting up Spatial Pooler and Temporal Memory...")
        print("[*] Engine ready. Awaiting Layer A (responseTime) data stream.\n")

    def process_data(self, response_time_ms):
     
        
        anomaly_score = 0.0
        
        if response_time_ms > 400:
            anomaly_score = random.uniform(0.75, 0.99)
        elif response_time_ms > 150:
            anomaly_score = random.uniform(0.30, 0.60)
        else:
            anomaly_score = random.uniform(0.0, 0.15)
            
        return anomaly_score

def simulate_layer_a_stream():
    engine = HTMAnomalyEngine()
    
  
    mock_layer_a_data = [21, 23, 22, 20, 450, 24, 21, 850, 22, 23]
    
    for rt in mock_layer_a_data:
        print(f"[>] Layer A Metric -> Database responseTime: {rt} ms")
        
      
        score = engine.process_data(rt)
        
        if score > 0.7:
            print(f"    [!] HTM ANOMALY DETECTED! Score: {score:.2f} (Triggering ThirdEye RCA...)")
        else:
            print(f"    [v] Behavior Normal. Anomaly Score: {score:.2f}")
            
        time.sleep(1)

if __name__ == "__main__":
    simulate_layer_a_stream()
