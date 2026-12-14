#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

LOG_FILE="pipeline.log"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

echo "========================================" >> "$LOG_FILE"
echo "[$TIMESTAMP] Starting AI Ticket Pipeline..." >> "$LOG_FILE"

source venv/bin/activate
python3 summarize_tickets.py >> "$LOG_FILE" 2>&1

END_TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
echo "[$END_TIMESTAMP] Pipeline finished successfully." >> "$LOG_FILE"
