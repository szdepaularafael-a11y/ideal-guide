import sys
import time
import json
import threading

class CloudCoreEngine:
    def __init__(self):
        self.active = True
        self.metrics = {
            "status": "ONLINE",
            "latency_ms": 12,
            "nodes_connected": 4
        }

    def telemetry_loop(self):
        print("[NÚCLEO] Inicializando motor de telemetria avançada...")
        while self.active:
            time.sleep(5)
            self.metrics["timestamp"] = time.time()
            print(f"[TELEMETRIA] Estado atualizado: {json.dumps(self.metrics)}")

    def start(self):
        t = threading.Thread(target=self.telemetry_loop, daemon=True)
        t.start()
        try:
            while self.active:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.active = False
        print("[NÚCLEO] Desligando sistemas de forma segura.")

if __name__ == "__main__":
    engine = CloudCoreEngine()
    engine.start()
