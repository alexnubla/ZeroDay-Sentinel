import json
import os
from datetime import datetime

# This script assumes sentinel.py has already run and populated a global list
# OR it re-runs the scanning logic. For efficiency, we will integrate 
# JSON generation directly into sentinel.py below instead of a separate script.

def save_dashboard_data(threats, source_count):
    """Saves filtered threats for the static website dashboard."""
    output = {
        "last_updated": datetime.now().isoformat(),
        "total_sources_monitored": source_count,
        "relevant_threats": threats
    }
    
    # Ensure public/data directory exists
    os.makedirs("public/data", exist_ok=True)
    
    with open("public/data/threats.json", "w") as f:
        json.dump(output, f, indent=2)
        
    print(f"💾 Dashboard data saved: {len(threats)} threats to public/data/threats.json")
