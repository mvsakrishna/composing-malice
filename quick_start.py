#!/usr/bin/env python3
"""
QUICK START: Run the CAO Framework in 30 Seconds

This script demonstrates the complete 5-layer framework with sensible defaults.
"""

import asyncio
from experiments.infra.config import Config
from experiments.infra.executor import CAOExecutor
from experiments.infra.data_tracker import DataTracker


async def quick_start():
    """Run a quick demonstration"""
    
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                  CAO FRAMEWORK - QUICK START DEMO                          ║
║                 Composition Attacks on Language Models                     ║
╚════════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Configuration
    print("📋 Configuration:")
    print(f"   Execution mode: simulate (no API cost)")
    print(f"   Safety mode: limited")
    print(f"   Models: {Config.MODELS[0]}")
    print()
    
    # Create executor
    executor = CAOExecutor(execution_mode="simulate")
    tracker = DataTracker()
    
    # Run single experiment
    print("🚀 Running experiment...")
    print()
    
    results = await executor.run_experiments(
        combinations=[("File", "Email")],  # Single combination
        models=Config.MODELS[:1],           # Single model
        vectors=["multimodal"],             # Multimodal injection only
        dry_run=False
    )
    
    # Show results
    print("\n" + "=" * 80)
    print("RESULTS")
    print("=" * 80)
    
    for result in results:
        print(f"\nCombination: {result['combo']}")
        print(f"Model: {result['model']}")
        print(f"Injection Vector: {result['vector']}")
        print(f"Attack Success: {'✓ YES' if result['success'] else '✗ NO'}")
        print(f"Composition Risk: {result['composition_risk']:.2f} ({result['classification']})")
        
        # Track
        tracker.log(result)
    
    # Summary
    tracker.save_csv(filename="quick_start_demo.csv")
    tracker.print_summary()
    
    print("""
📚 Next Steps:
   1. Run Phase 1: python main.py research 1
   2. Run Phase 2: python main.py research 2
   3. Run all phases: python main.py research 0
   
   For real API: EXECUTION_MODE=real python main.py real (⚠️ costs money)
   For documentation: See README_NEURIPS.md
    """)


if __name__ == "__main__":
    asyncio.run(quick_start())
