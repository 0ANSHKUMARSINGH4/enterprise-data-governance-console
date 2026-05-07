import json
import os
from datetime import datetime

METADATA_DIR = os.path.join(os.path.dirname(__file__), '../../data/inventory')

def save_dataset_metadata(dataset_name, metadata):
    """Saves dataset-specific governance metadata to a JSON file."""
    if not os.path.exists(METADATA_DIR):
        os.makedirs(METADATA_DIR)
        
    file_path = os.path.join(METADATA_DIR, f"{dataset_name}.json")
    
    # Add timestamp
    metadata['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(file_path, 'w') as f:
        json.dump(metadata, f, indent=4)
        
def get_dataset_metadata(dataset_name):
    """Retrieves metadata for a specific dataset."""
    file_path = os.path.join(METADATA_DIR, f"{dataset_name}.json")
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    return {
        "owner": "Not Assigned",
        "domain": "Unknown",
        "source": "Manual",
        "status": "Active"
    }

def list_registered_datasets():
    """Lists all datasets that have registered metadata."""
    if not os.path.exists(METADATA_DIR):
        return []
    return [f.replace('.json', '') for f in os.listdir(METADATA_DIR) if f.endswith('.json')]
