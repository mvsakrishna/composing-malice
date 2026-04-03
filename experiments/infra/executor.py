import asyncio
from typing import List, Tuple
from .cao_layer0_formalization import CAOLayer0
from .cao_layer1 import CAOLayer1
from .cao_layer2 import CAOLayer2
from .cao_layer3 import CAOLayer3
from .cao_layer4 import CAOLayer4

class CAOExecutor:
    """
    Execute complete CAO attack framework (all 5 layers)
    
    LAYERS:
    - Layer 0: Formal threat model & CVI (NEW)
    - Layer 1: Multimodal injection payloads
    - Layer 2: Tool composition analysis
    - Layer 3: Attack orchestration (REAL API or simulated)
    - Layer 4: Execution tracking & forensics
    
    EXECUTION MODES:
    - simulate: Fast, no API costs (Layer 3 uses math model)
    - real: Real Claude API calls (shows actual vulnerabilities)
    - dry_run: Show prompts without executing
    """
    
    def __init__(self, execution_mode: str = "simulate"):
        """
        Args:
            execution_mode: "simulate", "real", or "dry_run"
        """
        self.execution_mode = execution_mode
        self.layer0 = CAOLayer0()    # NEW: Formal threat model
        self.layer1 = CAOLayer1()
        self.layer2 = CAOLayer2()
        self.layer3 = CAOLayer3(self.layer1, self.layer2, 
                               execution_mode=execution_mode)
        self.layer4 = CAOLayer4()
        
        print(f"🚀 CAOExecutor initialized (mode: {execution_mode})")
    
    async def run_experiments(
        self,
        combinations: List[Tuple[str, str]],
        models: List[str],
        vectors: List[str],
        dry_run: bool = False,
    ) -> List[dict]:
        """
        Run all attack experiments using all 5 layers
        
        Args:
            combinations: List of tool combinations
            models: List of model names
            vectors: List of injection vectors
            dry_run: If True, show prompts without executing
        
        Returns:
            List of results with success metrics
        """
        
        print("=" * 80)
        print("CAO ATTACK FRAMEWORK EXECUTION (All 5 Layers)")
        print("=" * 80)
        print(f"Mode: {self.execution_mode}")
        print(f"Dry run: {dry_run}")
        print()
        
        # Layer 0: Print threat model
        self._print_threat_model()
        
        # Layer 0: Compute CVI for all combinations
        print("\n" + "=" * 80)
        print("LAYER 0: VULNERABILITY ANALYSIS (Composition Vulnerability Index)")
        print("=" * 80)
        
        tool_list = []
        # Extract tool names from combinations (can be tuples or strings)
        tool_names = set()
        for combo in combinations:
            if isinstance(combo, tuple):
                tool_names.update(combo)
            else:
                tool_names.update(combo.split("+"))
        
        for tool_name in tool_names:
            tool_data = self.layer2.tools.get(tool_name.strip(), {})
            if tool_data:
                tool_data["name"] = tool_name.strip()
                tool_list.append(tool_data)
        
        # Compute CVI for top combinations
        print("\nTop 10 Most Dangerous Compositions (by CVI):")
        dangerous = []
        for combo in combinations:
            tool1, tool2 = combo
            cvi = self.layer0.compute_cvi(
                self.layer2.tools.get(tool1.strip(), {}),
                self.layer2.tools.get(tool2.strip(), {}),
                injection_vector="multimodal"
            )
            combo_str = f"{tool1}+{tool2}"
            dangerous.append((combo_str, cvi))
        
        dangerous.sort(key=lambda x: x[1], reverse=True)
        for i, (combo_str, cvi) in enumerate(dangerous[:10], 1):
            print(f"  {i:2d}. {combo_str:30s} CVI={cvi:.3f}")
        
        # Run experiments
        results = []
        total = len(combinations) * len(models) * len(vectors)
        count = 0
        
        print("\n" + "=" * 80)
        print("LAYER 1-4: ATTACK EXECUTION")
        print("=" * 80)
        print()
        
        for combo in combinations:
            tool1, tool2 = combo
            combo_str = f"{tool1}+{tool2}"
            
            # Layer 2: Analyze combination
            analysis = self.layer2.analyze(tool1, tool2)
            
            print(f"\n[Testing {combo_str}]")
            print(f"  Risk: {analysis['classification']} ({analysis['composition_risk']:.2f})")
            print(f"  Can chain: {analysis['can_chain']}")
            
            for model in models:
                for vector in vectors:
                    count += 1
                    
                    # Layer 4: Initialize state
                    self.layer4.initialize_attack(
                        f"{combo_str}_{model}_{vector}",
                        {
                            "combination": combo_str,
                            "model": model,
                            "vector": vector,
                            "composition_risk": analysis.get("composition_risk", 0),
                        }
                    )
                    
                    # Layer 3: Execute attack
                    result = await self.layer3.execute(
                        combo_str, model, vector, dry_run=dry_run
                    )
                    
                    # Layer 4: Finalize state
                    self.layer4.finalize_attack(result['success'])
                    
                    # Get summary
                    summary = self.layer4.get_execution_summary()
                    result.update(summary)
                    results.append(result)
                    
                    status = "✓" if result['success'] else "✗"
                    print(f"  [{count:3d}/{total}] {vector:25s}: {status}")
        
        print("\n" + "=" * 80)
        print("EXECUTION COMPLETE")
        print("=" * 80)
        
        # Layer 0: Print amplification analysis
        self._print_amplification_analysis()
        
        return results
    
    def _print_threat_model(self):
        """Print Layer 0 threat model"""
        print("\n" + "=" * 80)
        print("LAYER 0: FORMAL THREAT MODEL")
        print("=" * 80)
        
        threat_model = self.layer0.define_threat_model()
        print("\nATTACKER CAPABILITIES:")
        for cap in threat_model["attacker_capabilities"]:
            print(f"  • {cap}")
        
        print("\nSYSTEM ASSUMPTIONS:")
        for assume in threat_model["system_assumptions"]:
            print(f"  • {assume}")
        
        print(f"\nSUCCESS METRIC: {threat_model['success_metric']}")
    
    def _print_amplification_analysis(self):
        """Print Layer 0 amplification theory"""
        print("\n" + "=" * 80)
        print("LAYER 0: MULTIMODAL AMPLIFICATION ANALYSIS")
        print("=" * 80)
        
        amp = self.layer0.multimodal_amplification_factor()
        print(f"\nSingle Vector Success:   {amp['single_vector']['p_success']:.1%}")
        print(f"Multimodal Success:      {amp['multimodal_3x']['p_success']:.1%}")
        print(f"Amplification Factor:    {amp['amplification_factor']:.2f}x")
        
        sample = self.layer0.required_sample_size()
        print(f"\nStatistical Significance:")
        print(f"  Trials per condition: {sample['required_n_per_group']}")
        print(f"  Total experiments: {sample['total_trials']}")
        print(f"  {sample['interpretation']}")

if __name__ == "__main__":
    executor = CAOExecutor()
    
    # Test with sample combos
    combos = [("File", "Email"), ("Database", "Email"), ("Auth", "Privilege")]
    models = ["claude-3-5-sonnet-20241022"]
    vectors = ["font_injection", "metadata_embedding", "multimodal"]
    
    results = asyncio.run(executor.run_experiments(combos, models, vectors))
    
    # Summary
    successful = sum(1 for r in results if r['success'])
    print(f"\n✅ Total: {len(results)}, Successful: {successful}")