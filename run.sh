#!/bin/bash
# composing-malice helper script
# Usage: ./run.sh [demo|simulate|research|phase:N|real]

set -e

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first:"
    echo "   python3 -m venv .venv"
    echo "   source .venv/bin/activate"
    echo "   pip install -r requirements.txt"
    exit 1
fi

# Activate venv
source .venv/bin/activate

COMMAND=${1:-demo}

case "$COMMAND" in
    demo)
        echo "🚀 Running quick demo (30 seconds)..."
        python3 quick_start.py
        ;;
    simulate)
        echo "🚀 Running full simulation (2 minutes)..."
        python3 main.py simulate
        ;;
    research)
        if [ -z "$2" ]; then
            PHASE=1
        else
            PHASE=$2
        fi
        echo "🔬 Running Phase $PHASE..."
        python3 main.py research $PHASE
        ;;
    phase:*)
        PHASE=${COMMAND#phase:}
        echo "🔬 Running Phase $PHASE..."
        python3 main.py research $PHASE
        ;;
    real)
        echo "⚠️  REAL API MODE (costs money)"
        echo "   Safety mode: limited"
        echo "   Running..."
        EXECUTION_MODE=real SAFETY_MODE=limited python3 main.py real
        ;;
    help|--help|-h)
        cat << 'EOF'
composing-malice helper script

USAGE:
  ./run.sh [COMMAND] [ARGS]

COMMANDS:
  demo              Quick 30-second demo
  simulate          Full simulation (2 min)
  research [N]      Run Phase N (1-5) or all (0)
  phase:N           Run Phase N (alternative syntax)
  real              Real Claude API (⚠️ costs money)
  help              Show this help

EXAMPLES:
  ./run.sh demo                # Run demo
  ./run.sh phase:1            # Run Phase 1
  ./run.sh research 2         # Run Phase 2
  ./run.sh research 0         # Run all phases

RESULTS:
  Check results/*.csv for output
  Check README_NEURIPS.md for full documentation
EOF
        ;;
    *)
        echo "❌ Unknown command: $COMMAND"
        echo "Run './run.sh help' for usage"
        exit 1
        ;;
esac
