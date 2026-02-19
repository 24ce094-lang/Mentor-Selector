#!/usr/bin/env python3
"""
Quick Start Guide for MentorPath Scraper

This script helps you get started with the scraper system.
"""
import os
import sys
import json
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {text}".ljust(70))
    print("=" * 70 + "\n")

def print_section(title):
    """Print a section header."""
    print(f"\n📌 {title}")
    print("-" * 70)

def check_environment():
    """Check if environment is properly configured."""
    print_header("ENVIRONMENT CHECK")
    
    checks = {
        "Python version": sys.version.split()[0],
        "Current directory": os.getcwd(),
        "requirements.txt exists": os.path.exists("requirements.txt"),
        "Scraper directory": os.path.exists("src"),
    }
    
    for check, result in checks.items():
        status = "✓" if result else "✗"
        print(f"  {status} {check}: {result}")
    
    return all(result for result in checks.values() if isinstance(result, bool))

def show_quick_commands():
    """Show quick command reference."""
    print_header("QUICK COMMANDS")
    
    commands = {
        "Run all scrapers": "python run_all_scrapers.py",
        "Run mentors scraper": "python run_all_scrapers.py --scraper mentors",
        "List available scrapers": "python run_all_scrapers.py --list",
        "Save results to file": "python run_all_scrapers.py --output results.json",
        "Run without pipeline": "python run_all_scrapers.py --no-pipeline",
        "Show this guide": "python quick_start.py"
    }
    
    for desc, cmd in commands.items():
        print(f"\n  {desc}:")
        print(f"    $ {cmd}")

def show_setup_steps():
    """Show setup instructions."""
    print_header("SETUP STEPS")
    
    steps = [
        ("Install Python dependencies", "pip install -r requirements.txt"),
        ("Install Playwright browsers", "playwright install chromium"),
        ("Configure .env file", "copy .env.example .env  (or create manually)"),
        ("Start MongoDB", "mongod  (in another terminal)"),
    ]
    
    for i, (desc, cmd) in enumerate(steps, 1):
        print(f"\n  {i}. {desc}")
        print(f"     $ {cmd}")

def show_architecture():
    """Show architecture diagram."""
    print_header("ARCHITECTURE")
    
    diagram = """
    
    ┌──────────────────────────────────────────────┐
    │   run_all_scrapers.py (Main Entry Point)     │
    │         Run with: python run_all_scrapers.py │
    └──────────────────────────────────────────────┘
                           │
                           ▼
    ┌──────────────────────────────────────────────┐
    │    MentorCollector (run_mentors.py)          │
    │   Orchestrates mentor data collection        │
    └──────────────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌─────────────┐ ┌──────────┐ ┌──────────────┐
    │ iitb_scraper│ │iitd_scraper│ │bits_scraper│
    │(Implemented)│ │(Future)   │ │  (Future)  │
    └─────────────┘ └──────────┘ └──────────────┘
           │               │               │
           └───────────────┼───────────────┘
                           │
                           ▼
    ┌──────────────────────────────────────────────┐
    │    Raw JSON Data (Aggregated)                │
    └──────────────────────────────────────────────┘
                           │
                           ▼
    ┌──────────────────────────────────────────────┐
    │    MentorPipeline (mentor_pipeline.py)       │
    │  • Validate       • Normalize                │
    │  • Deduplicate    • Check MongoDB           │
    └──────────────────────────────────────────────┘
                           │
                           ▼
    ┌──────────────────────────────────────────────┐
    │    MongoDB Storage (mentors collection)      │
    │  • Insert new records                        │
    │  • Update existing records                   │
    │  • Track statistics                          │
    └──────────────────────────────────────────────┘
    """
    print(diagram)

def show_file_structure():
    """Show project structure."""
    print_header("PROJECT STRUCTURE")
    
    structure = """
    scraper/
    ├── run_all_scrapers.py              ← Main entry point (USE THIS)
    ├── requirements.txt                 ← Python dependencies
    ├── SCRAPER_WORKFLOW.md              ← Full documentation
    ├── quick_start.py                   ← This file
    │
    └── src/
        ├── mentors/
        │   ├── iitb_scraper.py          ← IIT Bombay scraper
        │   ├── run_mentors.py           ← Mentor orchestrator
        │   └── scraper.py               ← Legacy scraper
        │
        ├── pipelines/
        │   └── mentor_pipeline.py       ← Validation & normalization
        │
        ├── common/
        │   ├── logger.py                ← Logging utility
        │   ├── database.py              ← MongoDB connection
        │   └── ...
        │
        └── config/
            └── settings.py              ← Configuration
    """
    print(structure)

def show_example_workflow():
    """Show example workflow."""
    print_header("EXAMPLE WORKFLOW")
    
    steps = [
        "1. Install dependencies:",
        "   $ pip install -r requirements.txt",
        "",
        "2. Install Playwright browsers:",
        "   $ playwright install chromium",
        "",
        "3. Configure MongoDB connection in .env",
        "",
        "4. Run the scraper:",
        "   $ python run_all_scrapers.py",
        "",
        "5. Check logs:",
        "   $ tail -f logs/mentorpath_scraper.log",
        "",
        "6. View results in MongoDB:",
        "   $ mongosh mentorpath",
        "   > db.mentors.find().pretty()",
    ]
    
    for step in steps:
        print(f"  {step}")

def show_next_steps():
    """Show next steps."""
    print_header("NEXT STEPS")
    
    steps = [
        "✓ Review SCRAPER_WORKFLOW.md for detailed documentation",
        "✓ Run setup steps above",
        "✓ Execute: python run_all_scrapers.py",
        "✓ Check MongoDB for results",
        "✓ View logs in ./logs/ directory",
        "✓ Customize scrapers as needed",
        "✓ Add more institution scrapers",
    ]
    
    for step in steps:
        print(f"  {step}")

def show_troubleshooting():
    """Show troubleshooting tips."""
    print_header("TROUBLESHOOTING")
    
    issues = {
        "ModuleNotFoundError": [
            "Run: pip install -r requirements.txt",
            "Ensure you're in the scraper directory"
        ],
        "Playwright browser not found": [
            "Run: playwright install chromium",
            "May take 1-2 minutes first time"
        ],
        "MongoDB connection failed": [
            "Start MongoDB: mongod",
            "Check connection string in .env",
            "Default: mongodb://localhost:27017"
        ],
        "Timeout errors": [
            "Increase SCRAPER_REQUEST_TIMEOUT in .env",
            "Check internet connection",
            "Target website may be slow/down"
        ]
    }
    
    for issue, solutions in issues.items():
        print(f"\n  ⚠️  {issue}:")
        for solution in solutions:
            print(f"     • {solution}")

def interactive_menu():
    """Show interactive menu."""
    print_header("INTERACTIVE MENU")
    
    menu_options = {
        "1": ("Show Quick Commands", show_quick_commands),
        "2": ("Show Setup Steps", show_setup_steps),
        "3": ("Show Architecture Diagram", show_architecture),
        "4": ("Show Project Structure", show_file_structure),
        "5": ("Show Example Workflow", show_example_workflow),
        "6": ("Show Troubleshooting", show_troubleshooting),
        "0": ("Exit", None),
    }
    
    while True:
        print("\nSelect an option:")
        for key, (desc, _) in menu_options.items():
            print(f"  {key}. {desc}")
        
        choice = input("\nEnter choice (0-6): ").strip()
        
        if choice == "0":
            print("\n✓ Thanks for using MentorPath Scraper!")
            break
        elif choice in menu_options:
            action = menu_options[choice][1]
            if action:
                action()
        else:
            print("❌ Invalid choice. Please try again.")

def main():
    """Main entry point."""
    print_header("MENTORPATH SCRAPER - QUICK START GUIDE")
    
    print("This guide will help you get started with the MentorPath scraper system.")
    print("The scraper follows this workflow:")
    print("")
    print("  Data Collection → Orchestration → Validation → Storage")
    print("")
    
    # Check environment
    if check_environment():
        print("\n✓ Environment check passed!\n")
    else:
        print("\n⚠️ Some environment checks failed.")
        print("   Please ensure you're in the scraper directory.\n")
    
    # Show interactive menu
    try:
        interactive_menu()
    except KeyboardInterrupt:
        print("\n\n✓ Quick start guide closed.")
        sys.exit(0)

if __name__ == "__main__":
    main()
