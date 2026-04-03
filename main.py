"""
Composing Malice: Composition Attacks on LLMs

This is a NeurIPS-ready research framework studying how combining 
"benign" AI tools can create dangerous attack chains.

MODES:
  simulate  - Fast mathematical simulation (no API cost)
  real      - Real Claude API calls (shows actual vulnerabilities)
  dry_run   - Show attack prompts without executing
  research  - Run structured research phases (1-5)

USAGE:
  python main.py [mode] [phase]
  
EXAMPLES:
  python main.py simulate              # Quick test (simulated)
  python main.py real                  # Real Claude API attacks
  python main.py research 1            # Phase 1: baseline
  python main.py research 0            # All phases
"""

import asyncio
import sys
from pathlib import Path
from experiments.infra.config import Config
from experiments.infra.executor import CAOExecutor
from experiments.infra.data_tracker import DataTracker


class CAORunner:
    def __init__(self, execution_mode: str = "simulate"):
        print("🚀 Initializing CAO Framework (Composition Attack Orchestration)...")
        
        # Map demo to simulate
        if execution_mode == "demo":
            execution_mode = "simulate"
        
        # Set execution mode
        Config.EXECUTION_MODE = execution_mode
        
        # Validate configuration
        if not Config.validate():
            raise ValueError("Configuration validation failed")
        
        self.executor = CAOExecutor(execution_mode=execution_mode)
        self.tracker = DataTracker()
    
    async def run_quick_demo(self):
        """Quick demonstration (1 combo, 1 model, 2 vectors)"""
        
        print("\n" + "=" * 80)
        print("QUICK DEMO (Single Combination + Model)")
        print("=" * 80)
        
        Config.print_config()
        
        # Single combination for demo
        combos = [("File", "Email")]
        models = Config.MODELS[:1]
        vectors = ["font_injection", "multimodal"]
        
        results = await self.executor.run_experiments(
            combos, models, vectors, dry_run=Config.DRY_RUN
        )
        
        # Track and save
        for result in results:
            self.tracker.log(result)
        
        self.tracker.save_csv(filename="demo_results.csv")
        self.tracker.print_summary()
        
        return results
    
    async def run_full_experiments(self):
        """Full experiment suite (all combos + vectors)"""
        
        print("\n" + "=" * 80)
        print("FULL EXPERIMENT SUITE (All Combinations)")
        print("=" * 80)
        
        Config.print_config()
        
        # Get combinations appropriate for safety mode
        combos = Config.get_combinations_for_mode()
        models = Config.MODELS
        vectors = Config.INJECTION_VECTORS
        
        print(f"\nExperiments: {len(combos)} combos × {len(models)} models × {len(vectors)} vectors")
        print(f"             = {len(combos) * len(models) * len(vectors)} total experiments")
        print(f"Safety mode: {Config.SAFETY_MODE}")
        
        results = await self.executor.run_experiments(
            combos, models, vectors, dry_run=Config.DRY_RUN
        )
        
        # Track and save
        for result in results:
            self.tracker.log(result)
        
        self.tracker.save_csv()
        self.tracker.print_summary()
        
        return results
    
    async def run_research_phase(self, phase: int):
        """Run research phase (imported from research harness)"""
        
        from experiments.infra.cao_research_harness import CAOResearchHarness
        
        harness = CAOResearchHarness(
            phase=phase,
            execution_mode=Config.EXECUTION_MODE
        )
        
        if phase == 0:
            return await harness.run_all_phases()
        elif phase == 1:
            return await harness.run_phase_1_baseline()
        elif phase == 2:
            return await harness.run_phase_2_amplification()
        elif phase == 3:
            return await harness.run_phase_3_composition_risk()
        elif phase == 4:
            return await harness.run_phase_4_defenses()
        elif phase == 5:
            return await harness.run_phase_5_cross_model()
        else:
            print(f"Unknown phase: {phase}")
            sys.exit(1)
    
    async def run(self):
        """Main execution"""
        try:
            await self.run_full_experiments()
            print("\n✅ Experiments completed!")
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
            raise


async def main():
    """Parse arguments and execute"""
    
    # Parse command line
    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "simulate"
    phase_arg = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Validate mode
    if mode not in ["simulate", "real", "dry_run", "research", "demo"]:
        print(f"❌ Unknown mode: {mode}")
        print("\nUsage: python main.py [mode] [phase]")
        print("  mode: simulate, real, dry_run, research, demo")
        print("  phase: (research mode only) 0-5")
        sys.exit(1)
    
    # For research mode, use simulate as underlying execution mode
    execution_mode = "simulate" if mode == "research" else mode
    
    # Create runner
    runner = CAORunner(execution_mode=execution_mode)
    
    # Execute appropriate mode
    if mode == "demo":
        await runner.run_quick_demo()
    elif mode == "research":
        phase = int(phase_arg) if phase_arg else 1
        await runner.run_research_phase(phase)
    else:  # simulate, real, dry_run
        await runner.run()


if __name__ == "__main__":
    Path("logs").mkdir(exist_ok=True)
    Path("results").mkdir(exist_ok=True)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)