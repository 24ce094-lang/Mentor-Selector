Set-Location -Path $PSScriptRoot
if (-Not (Test-Path .venv)) { python -m venv .venv }
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

python src/mentors/iit_bombay_scraper.py
python src/mentors/iit_roorkee_scraper.py
python src/mentors/iit_kanpur_scraper.py
python src/mentors/iit_ropar_scraper.py
python src/mentors/iit_indore_cse_scraper.py
python src/mentors/iit_jammu_faculty_scraper.py
python src/mentors/iittp_cse_scraper.py
python src/mentors/iitbbs_faculty_scraper.py
python src/mentors/iitism_faculty_scraper.py

python src/pipeline/mentor_pipeline.py

Write-Host "Scraper run complete. JSON files generated and pipeline executed."
