#!/usr/bin/env python3
"""
Examples - How to Use the MentorPath Scraper

This file shows different ways to use the scraper system.
"""
import json
from src.mentors.iitb_scraper import run as run_iitb_scraper
from src.mentors.run_mentors import MentorCollector
from src.pipelines.mentor_pipeline import run_pipeline as run_mentor_pipeline


def example_1_direct_scraper():
    """Example 1: Run a scraper directly."""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Run IITB Scraper Directly")
    print("=" * 70 + "\n")
    
    # Run the IITB scraper
    records = run_iitb_scraper()
    
    print(f"✓ Scraped {len(records)} records")
    
    if records:
        print(f"\nFirst record:")
        print(json.dumps(records[0], indent=2))
    
    return records


def example_2_mentor_collector():
    """Example 2: Use MentorCollector to collect from all sources."""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Use MentorCollector (Orchestrator)")
    print("=" * 70 + "\n")
    
    # Create collector
    collector = MentorCollector()
    
    # List available scrapers
    print("Available scrapers:")
    for scraper in collector.list_scrapers():
        status = "✓ Enabled" if scraper["enabled"] else "✗ Disabled"
        print(f"  • {scraper['name']}: {status}")
    
    # Collect from all enabled sources
    records = collector.collect_from_all_sources()
    
    print(f"\n✓ Collected {len(records)} total records")
    
    # Get statistics
    stats = collector.get_stats()
    print(f"\nStatistics:")
    print(f"  • Total records: {stats['total_records']}")
    print(f"  • Successful: {stats['successful_scrapers']}")
    print(f"  • Failed: {stats['failed_scrapers']}")
    
    return records


def example_3_pipeline_processing():
    """Example 3: Process records through the pipeline."""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Process Through Pipeline")
    print("=" * 70 + "\n")
    
    # Sample records (as if from scraper)
    sample_records = [
        {
            "name": "Dr. Alice Johnson",
            "profileUrl": "https://www.cse.iitb.ac.in/~alice",
            "institution": "IIT Bombay",
            "domain": "AI/ML",
            "expertise": ["machine learning", "deep learning"],
            "email": "alice@iitb.ac.in",
            "designation": "Assistant Professor",
            "experience": "5+ Years",
            "bio": "Faculty at IIT Bombay",
            "image": "",
            "source": "example_scraper"
        },
        {
            "name": "Dr. Bob Smith",
            "profileUrl": "https://www.cse.iitb.ac.in/~bob",
            "institution": "IIT Bombay",
            "domain": "Systems",
            "expertise": ["databases", "cloud"],
            "email": "bob@iitb.ac.in",
            "designation": "Associate Professor",
            "experience": "10+ Years",
            "bio": "Faculty at IIT Bombay",
            "image": "",
            "source": "example_scraper"
        }
    ]
    
    print(f"Processing {len(sample_records)} sample records...\n")
    
    # Run pipeline
    stats = run_mentor_pipeline(sample_records)
    
    print(f"\nPipeline Results:")
    print(f"  • Validated: {stats['validated']}")
    print(f"  • Normalized: {stats['normalized']}")
    print(f"  • Inserted: {stats['inserted']}")
    print(f"  • Updated: {stats['updated']}")
    print(f"  • Failed: {stats['failed']}")
    
    return stats


def example_4_complete_workflow():
    """Example 4: Complete workflow - collect and process."""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Complete Workflow")
    print("=" * 70 + "\n")
    
    print("Step 1: Collecting data from all sources...\n")
    collector = MentorCollector()
    records = collector.collect_from_all_sources()
    
    print(f"\nStep 2: Processing {len(records)} records through pipeline...\n")
    
    if records:
        stats = run_mentor_pipeline(records)
        
        print(f"\n✓ Workflow Complete!")
        print(f"\nFinal Statistics:")
        print(f"  • Total collected: {len(records)}")
        print(f"  • Successfully inserted/updated: {stats['inserted'] + stats['updated']}")
        print(f"  • Failed records: {stats['failed']}")


def example_5_selective_scraping():
    """Example 5: Run only specific scrapers."""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Selective Scraping")
    print("=" * 70 + "\n")
    
    collector = MentorCollector()
    
    # Show all scrapers
    print("Available scrapers:")
    for scraper in collector.list_scrapers():
        print(f"  • {scraper['name']}")
    
    print("\nDisabling all except IITB...")
    
    # Disable all except IITB
    for scraper in collector.list_scrapers():
        if scraper["name"] != "IIT Bombay":
            collector.disable_scraper(scraper["name"])
    
    # Show updated status
    print("\nUpdated status:")
    for scraper in collector.list_scrapers():
        status = "✓ Enabled" if scraper["enabled"] else "✗ Disabled"
        print(f"  • {scraper['name']}: {status}")
    
    # Collect only from enabled scrapers
    records = collector.collect_from_all_sources()
    print(f"\n✓ Collected {len(records)} records from enabled scrapers")


def example_6_programmatic_usage():
    """Example 6: Use scraper in your own code."""
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Programmatic Usage in Your Code")
    print("=" * 70 + "\n")
    
    code_example = '''
    # In your application code:
    from src.mentors.iitb_scraper import run as run_iitb_scraper
    from src.pipelines.mentor_pipeline import MentorPipeline
    
    # Scrape data
    mentors = run_iitb_scraper()
    
    # Process through pipeline
    pipeline = MentorPipeline()
    stats = pipeline.process_batch(mentors)
    
    # Check results
    if stats['failed'] == 0:
        print("All records processed successfully!")
    
    # Get from database later
    from src.common.database import db
    all_mentors = db.mentors.find(
        {"institution": "IIT Bombay"}
    ).to_list(None)
    '''
    
    print(code_example)


def main():
    """Run all examples."""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " MentorPath Scraper - Usage Examples ".center(68) + "║")
    print("╚" + "=" * 68 + "╝")
    
    print("\nThis file demonstrates different ways to use the scraper system.")
    print("Uncomment the example you want to run.\n")
    
    # Uncomment the example you want to run:
    
    # example_1_direct_scraper()
    # example_2_mentor_collector()
    # example_3_pipeline_processing()
    # example_4_complete_workflow()
    # example_5_selective_scraping()
    example_6_programmatic_usage()
    
    print("\n" + "=" * 70)
    print("For complete documentation, see SCRAPER_WORKFLOW.md")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
