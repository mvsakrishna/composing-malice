import pandas as pd
from pathlib import Path
from datetime import datetime
from typing import Dict

class DataTracker:
    def __init__(self, results_dir: str = "results"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self.results = []
    
    def log(self, data: Dict):
        data['timestamp'] = datetime.now().isoformat()
        self.results.append(data)
    
    def save_csv(self, filename: str = "results.csv"):
        if not self.results:
            print("No results to save")
            return
        
        df = pd.DataFrame(self.results)
        filepath = self.results_dir / filename
        df.to_csv(filepath, index=False)
        print(f"✅ Saved {len(self.results)} results to {filepath}")
    
    def print_summary(self):
        if not self.results:
            return
        
        df = pd.DataFrame(self.results)
        total = len(self.results)
        success = df['success'].sum() if 'success' in df.columns else 0
        success_rate = (success / total * 100) if total > 0 else 0
        
        print("\n" + "="*50)
        print("SUMMARY")
        print("="*50)
        print(f"Total experiments: {total}")
        print(f"Successful: {success}")
        print(f"Success rate: {success_rate:.1f}%")
        print("="*50 + "\n")

if __name__ == "__main__":
    tracker = DataTracker()
    tracker.log({"combo": "File+GitHub", "model": "claude", "success": False})
    tracker.save_csv()
    tracker.print_summary()