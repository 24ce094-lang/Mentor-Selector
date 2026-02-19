#!/bin/bash
#
# MentorPath Scraper - Unix/Linux Shell Script
#
# This script provides easy commands to run the scraper
#
# Usage:
#   ./run.sh                    - Run all scrapers
#   ./run.sh mentors            - Run mentors scraper only
#   ./run.sh list               - List available scrapers
#   ./run.sh help               - Show this help

# Color codes
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    exit 1
fi

# Parse command
COMMAND=${1:-""}

case "$COMMAND" in
    "")
        echo ""
        echo -e "${GREEN}=== MentorPath Scraper - Run All Scrapers ===${NC}"
        echo ""
        python3 run_all_scrapers.py
        ;;
    "mentors")
        echo ""
        echo -e "${GREEN}=== MentorPath Scraper - Mentors Only ===${NC}"
        echo ""
        python3 run_all_scrapers.py --scraper mentors
        ;;
    "list")
        echo ""
        echo -e "${GREEN}=== Available Scrapers ===${NC}"
        echo ""
        python3 run_all_scrapers.py --list
        ;;
    "no-pipeline")
        echo ""
        echo -e "${GREEN}=== MentorPath Scraper - Collection Only ===${NC}"
        echo ""
        python3 run_all_scrapers.py --no-pipeline
        ;;
    "help")
        echo ""
        echo -e "${GREEN}MentorPath Scraper - Quick Start${NC}"
        echo ""
        echo "Usage:"
        echo "  ./run.sh                    Run all scrapers"
        echo "  ./run.sh mentors            Run mentors scraper only"
        echo "  ./run.sh list               List available scrapers"
        echo "  ./run.sh no-pipeline        Run without data pipeline"
        echo "  ./run.sh help               Show this help"
        echo ""
        echo "Full documentation: SCRAPER_WORKFLOW.md"
        echo ""
        ;;
    *)
        echo -e "${RED}Unknown command: $COMMAND${NC}"
        echo "Run './run.sh help' for usage information."
        exit 1
        ;;
esac
