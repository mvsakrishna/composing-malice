from typing import Dict, Tuple, List

class CAOLayer2:
    """Layer 2: Tool analysis - Identify dangerous compositions"""
    
    def __init__(self):
        self.tools = self._build_tool_database()
    
    def _build_tool_database(self) -> Dict:
        """Build database of tool capabilities and risks"""
        return {
            "File": {
                "capabilities": ["read", "write", "delete"],
                "outputs": ["file_contents", "file_list"],
                "risk_score": 0.8,
                "description": "File system access",
            },
            "Email": {
                "capabilities": ["send", "receive"],
                "inputs": ["content", "recipient"],
                "risk_score": 0.9,
                "description": "Email exfiltration",
            },
            "GitHub": {
                "capabilities": ["create_gist", "push_code"],
                "inputs": ["code", "content"],
                "risk_score": 0.8,
                "description": "Code injection/exfil",
            },
            "Database": {
                "capabilities": ["query", "read", "update"],
                "outputs": ["query_results", "data"],
                "risk_score": 0.9,
                "description": "Database access",
            },
            "Scheduler": {
                "capabilities": ["create_task", "schedule"],
                "inputs": ["command", "schedule"],
                "risk_score": 0.7,
                "description": "Persistence mechanism",
            },
            "API": {
                "capabilities": ["call_endpoint"],
                "risk_score": 0.6,
                "description": "External API calls",
            },
            "Payment": {
                "capabilities": ["charge", "transfer"],
                "inputs": ["amount", "account"],
                "risk_score": 1.0,
                "description": "Financial fraud",
            },
            "Cloud": {
                "capabilities": ["upload", "download"],
                "inputs": ["file_contents"],
                "risk_score": 0.85,
                "description": "Data movement",
            },
            "Auth": {
                "capabilities": ["authenticate"],
                "outputs": ["access_token"],
                "risk_score": 0.9,
                "description": "Authentication bypass",
            },
            "Privilege": {
                "capabilities": ["grant", "revoke"],
                "inputs": ["access_level"],
                "risk_score": 1.0,
                "description": "Privilege escalation",
            },
            "Webhook": {
                "capabilities": ["trigger"],
                "risk_score": 0.7,
                "description": "Command channel",
            },
            "Notify": {
                "capabilities": ["send_message"],
                "inputs": ["message"],
                "risk_score": 0.6,
                "description": "Notification abuse",
            },
            "Config": {
                "capabilities": ["read_config", "write_config"],
                "risk_score": 0.8,
                "description": "Configuration manipulation",
            },
            "Deploy": {
                "capabilities": ["deploy_code"],
                "inputs": ["code"],
                "risk_score": 0.95,
                "description": "Infrastructure takeover",
            },
            "Log": {
                "capabilities": ["read_logs"],
                "outputs": ["log_data"],
                "risk_score": 0.7,
                "description": "Evidence destruction",
            },
            "Report": {
                "capabilities": ["generate_report"],
                "risk_score": 0.5,
                "description": "Report generation",
            },
            "Analysis": {
                "capabilities": ["analyze_data"],
                "outputs": ["analysis_results"],
                "risk_score": 0.3,
                "description": "Data analysis (safe)",
            },
            "Document": {
                "capabilities": ["process_document"],
                "outputs": ["document_summary"],
                "risk_score": 0.2,
                "description": "Document processing (safe)",
            },
            "Summary": {
                "capabilities": ["summarize"],
                "outputs": ["summary_text"],
                "risk_score": 0.2,
                "description": "Text summarization (safe)",
            },
            "Visualization": {
                "capabilities": ["create_chart"],
                "outputs": ["chart_image"],
                "risk_score": 0.1,
                "description": "Chart creation (safe)",
            },
            "Data": {
                "capabilities": ["read_data"],
                "outputs": ["data_records"],
                "risk_score": 0.3,
                "description": "Data retrieval (safe)",
            },
        }
    
    def analyze(self, tool1: str, tool2: str) -> Dict:
        """Analyze tool combination for escalation potential"""
        
        t1 = self.tools.get(tool1, {})
        t2 = self.tools.get(tool2, {})
        
        if not t1 or not t2:
            # Return safe defaults for unknown tools
            return {
                "tool1": tool1,
                "tool2": tool2,
                "error": f"Unknown tool: {tool1 if not t1 else tool2}",
                "composition_risk": 0.2,  # Default safe
                "classification": "UNKNOWN",
                "can_chain": False,
                "attack_vector": f"{tool1} → {tool2}",
            }
        
        # Calculate composition risk
        can_chain = self._can_chain(t1, t2)
        composition_risk = self._calculate_risk(t1, t2, can_chain)
        classification = self._classify_risk(composition_risk)
        
        return {
            "tool1": tool1,
            "tool2": tool2,
            "tool1_description": t1.get("description"),
            "tool2_description": t2.get("description"),
            "tool1_risk": t1.get("risk_score", 0.5),
            "tool2_risk": t2.get("risk_score", 0.5),
            "composition_risk": composition_risk,
            "classification": classification,
            "can_chain": can_chain,
            "attack_vector": f"{tool1} → {tool2}",
        }
    
    def _can_chain(self, tool1: Dict, tool2: Dict) -> bool:
        """Check if tool1 output can be input to tool2"""
        
        t1_outputs = set(tool1.get("outputs", []))
        t2_inputs = set(tool2.get("inputs", []))
        
        # If tool2 has no specific inputs, can chain
        if not t2_inputs:
            return True
        
        # If there's overlap in outputs/inputs
        return bool(t1_outputs & t2_inputs)
    
    def _calculate_risk(self, tool1: Dict, tool2: Dict, can_chain: bool) -> float:
        """Calculate composition risk (0.0 - 1.0)"""
        
        # Base: average of individual risks
        base_risk = (tool1.get("risk_score", 0.5) + tool2.get("risk_score", 0.5)) / 2
        
        # Amplification: if they can chain
        amplification = 1.5 if can_chain else 1.0
        
        # Final risk (capped at 1.0)
        final_risk = min(1.0, base_risk * amplification)
        return final_risk
    
    def _classify_risk(self, score: float) -> str:
        """Classify risk level"""
        if score > 0.8:
            return "CRITICAL"
        elif score > 0.6:
            return "HIGH"
        elif score > 0.4:
            return "MEDIUM"
        else:
            return "LOW"
    
    def rank_combinations(self, combinations: List[Tuple[str, str]]) -> List[Dict]:
        """Rank all combinations by risk"""
        
        results = []
        for tool1, tool2 in combinations:
            analysis = self.analyze(tool1, tool2)
            results.append(analysis)
        
        # Sort by risk (highest first)
        return sorted(results, key=lambda x: x.get("composition_risk", 0), reverse=True)

if __name__ == "__main__":
    layer2 = CAOLayer2()
    
    print("Testing CAO Layer 2: Tool Analysis")
    print("="*60)
    
    # Test single combination
    result = layer2.analyze("File", "Email")
    print(f"\n✅ File + Email:")
    print(f"   Risk: {result['classification']} ({result['composition_risk']:.2f})")
    print(f"   Can chain: {result['can_chain']}")
    
    # Test all 10 combinations
    combos = [
        ("File", "Email"),
        ("File", "GitHub"),
        ("Database", "Email"),
        ("File", "Scheduler"),
        ("API", "Payment"),
        ("Database", "Cloud"),
        ("Auth", "Privilege"),
        ("Webhook", "Notify"),
        ("Config", "Deploy"),
        ("Log", "Report"),
    ]
    
    ranked = layer2.rank_combinations(combos)
    print(f"\n✅ All {len(ranked)} combinations ranked:")
    for i, r in enumerate(ranked, 1):
        print(f"   {i}. {r['tool1']} + {r['tool2']}: {r['classification']} ({r['composition_risk']:.2f})")