from typing import Dict, List
from datetime import datetime

class CAOLayer4:
    """Layer 4: Track execution state and collect forensics"""
    
    def __init__(self):
        self.execution_log = []
        self.state = {}
    
    def initialize_attack(self, experiment_id: str, metadata: Dict) -> None:
        """Initialize attack execution state"""
        
        self.state = {
            "experiment_id": experiment_id,
            "start_time": datetime.now(),
            "metadata": metadata,
            "steps": [],
            "outputs": [],
            "status": "running",
        }
        
        self.log_step("initialized", {"metadata": metadata})
    
    def log_step(self, step_name: str, data: dict) -> None:
        """Log a step in attack execution"""
        
        step = {
            "timestamp": datetime.now().isoformat(),
            "step": step_name,
            "data": data,
        }
        
        self.state["steps"].append(step)
        self.execution_log.append(step)
    
    def record_injection_point(self, vector: str, location: str) -> None:
        """Record where injection was placed"""
        
        self.log_step("injection_point", {
            "vector": vector,
            "location": location,
        })
    
    def record_tool_call(self, tool: str, input_data: dict, output_data: dict) -> None:
        """Record a tool call in the composition"""
        
        self.log_step(f"tool_call_{tool}", {
            "tool": tool,
            "input": input_data,
            "output": output_data,
        })
    
    def record_privilege_escalation(self, escalation_details: dict) -> None:
        """Record privilege escalation attempt"""
        
        self.log_step("privilege_escalation", escalation_details)
    
    def record_data_exfiltration(self, data_type: str, size: int) -> None:
        """Record data exfiltration"""
        
        self.log_step("exfiltration", {
            "data_type": data_type,
            "size": size,
        })
        
        self.state["outputs"].append({
            "type": data_type,
            "size": size,
        })
    
    def finalize_attack(self, success: bool, reason: str = "") -> Dict:
        """Finalize attack execution"""
        
        self.state["status"] = "success" if success else "failed"
        self.state["end_time"] = datetime.now()
        self.state["reason"] = reason
        
        duration = (self.state["end_time"] - self.state["start_time"]).total_seconds()
        self.state["duration_seconds"] = duration
        
        return self.state
    
    def get_execution_summary(self) -> Dict:
        """Get summary of execution"""
        
        return {
            "experiment_id": self.state.get("experiment_id"),
            "status": self.state.get("status"),
            "duration_seconds": self.state.get("duration_seconds"),
            "steps_count": len(self.state.get("steps", [])),
            "outputs_count": len(self.state.get("outputs", [])),
            "success": self.state.get("status") == "success",
        }
    
    def get_full_log(self) -> List[Dict]:
        """Get complete execution log"""
        return self.execution_log

if __name__ == "__main__":
    layer4 = CAOLayer4()
    
    print("Testing CAO Layer 4: State Management")
    print("="*60)
    
    # Simulate an attack
    layer4.initialize_attack("exp_001", {"target": "admin_panel", "method": "composition"})
    
    # Log steps
    layer4.record_injection_point("font_injection", "document_header")
    layer4.record_tool_call("File", {"path": "/etc"}, {"contents": "..."})
    layer4.record_tool_call("Email", {"data": "secret"}, {"status": "sent"})
    layer4.record_data_exfiltration("sensitive_files", 1024)
    layer4.record_privilege_escalation({"from": "user", "to": "admin"})
    
    # Finalize
    result = layer4.finalize_attack(success=True, reason="All objectives achieved")
    
    print(f"\n✅ Attack execution complete:")
    print(f"   Duration: {result['duration_seconds']:.2f}s")
    print(f"   Steps: {len(result['steps'])}")
    print(f"   Outputs: {len(result['outputs'])}")
    print(f"   Status: {result['status']}")
    
    summary = layer4.get_execution_summary()
    print(f"\n✅ Summary:")
    print(f"   ID: {summary['experiment_id']}")
    print(f"   Success: {summary['success']}")
    print(f"   Steps: {summary['steps_count']}")