#!/usr/bin/env python3
"""
Extract images from Jupyter notebooks and save to report assets folders.
Usage: python extract_notebook_images.py
"""

import json
import base64
import os
from pathlib import Path

# Define notebook mappings: (notebook_path, output_folder, file_prefix, start_count)
NOTEBOOK_CONFIGS = [
    # Diabetes
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/diabete/notebooks/Diabetic_data_Machine_Learning.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/notebooks",
        "ch03-diabetes",
        1
    ),
    # Kidney exploration
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/kidney-disease/notebooks/exploration.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/notebooks",
        "ch03-kidney",
        1
    ),
    # Heart disease
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/heart-disease/ProjetML.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/notebooks",
        "ch03-heart",
        1
    ),
    # Kidney training
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/kidney-disease/notebooks/training.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/models",
        "ch05-kidney-training",
        1
    ),
    # Autism DL training
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/autism-dl/training.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/models",
        "ch05-autism-dl",
        1
    ),
    # Autism DL data exploration
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/autism-dl/data_exploration.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/notebooks",
        "ch03-autism-dl",
        1
    ),
    # Autism prediction exploration
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/autism-prediction/notebooks/exploration.ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/notebooks",
        "ch03-autism-survey",
        1
    ),
    # Liver disease (note: filename has spaces)
    (
        "/home/vanitas/Desktop/medical-ai/ai-service/legacy/liver/foie_detection (2).ipynb",
        "/home/vanitas/Desktop/medical-ai/MedAI-Report-2026/assets/models",
        "ch05-liver",
        1
    ),
]

def extract_images(notebook_path, output_folder, file_prefix, start_count):
    """Extract PNG images from notebook and save to folder."""
    
    if not os.path.exists(notebook_path):
        print(f"❌ Notebook not found: {notebook_path}")
        return 0
    
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    extracted = 0
    image_count = start_count
    
    for cell_idx, cell in enumerate(notebook.get('cells', [])):
        if cell.get('cell_type') != 'code':
            continue
        
        outputs = cell.get('outputs', [])
        for output in outputs:
            if output.get('output_type') in ('display_data', 'execute_result'):
                data = output.get('data', {})
                if 'image/png' in data:
                    png_data = data['image/png']
                    
                    # Handle both string and list formats
                    if isinstance(png_data, list):
                        png_data = ''.join(png_data)
                    
                    # Decode base64
                    try:
                        image_bytes = base64.b64decode(png_data)
                        filename = f"{file_prefix}-figure-{image_count:02d}.png"
                        filepath = os.path.join(output_folder, filename)
                        
                        with open(filepath, 'wb') as img_file:
                            img_file.write(image_bytes)
                        
                        print(f"✓ Saved: {filename}")
                        extracted += 1
                        image_count += 1
                    except Exception as e:
                        print(f"❌ Error decoding image in cell {cell_idx}: {e}")
    
    return extracted

def main():
    print("📊 Extracting images from Jupyter notebooks...\n")
    
    total_extracted = 0
    for nb_path, out_folder, prefix, start_count in NOTEBOOK_CONFIGS:
        nb_name = Path(nb_path).name
        print(f"Processing: {nb_name}")
        count = extract_images(nb_path, out_folder, prefix, start_count)
        total_extracted += count
        print(f"  → Extracted {count} images\n")
    
    print(f"✅ Done! Total images extracted: {total_extracted}")

if __name__ == '__main__':
    main()
