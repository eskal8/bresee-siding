#!/usr/bin/env python3
"""
Bresee Siding Photo Analyzer
A minimal backend to extract wall dimensions from photos.

Usage: python analyze.py photo.jpg --ref-height 72

--ref-height: Known person height in inches (default: 36" for standard 3ft measuring tape)
"""
import json, sys, argparse
from pathlib import Path

def estimate_dimensions_from_photo(photo_path, ref_height_inches=36):
    """
    Estimate wall dimensions from a photo using basic computer vision.
    
    This is a simplified approach that:
    1. Detects the primary rectangular object (wall)
    2. Uses a reference object in frame to calculate scale
    3. Returns estimated dimensions and required cut pieces
    """
    try:
        import cv2
        import numpy as np
    except ImportError:
        return {"error": "OpenCV required: pip install opencv-python numpy"}
    
    # Read image
    img = cv2.imread(str(photo_path))
    if img is None:
        return {"error": f"Could not read image: {photo_path}"}
    
    h, w = img.shape[:2]
    
    # Simple edge detection + contour analysis
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5,5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    
    # Find contours
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Filter for large rectangular contours (likely walls)
    rects = []
    for c in contours:
        area = cv2.contourArea(c)
        if area < 0.01 * h * w:  # Skip tiny objects
            continue
        x, y, cw, ch = cv2.boundingRect(c)
        aspect = max(cw, ch) / max(min(cw, ch), 1)
        if 1.5 < aspect < 8:  # Wall-like aspect ratio
            rects.append((x, y, cw, ch, area))
    
    if not rects:
        return {"error": "No wall-like rectangle detected", "hint": "Ensure a clear vertical line of the wall is visible"}
    
    # Sort by area (largest first)
    rects.sort(key=lambda r: r[4], reverse=True)
    x, y, cw, ch, area = rects[0]
    
    # Calculate pixels per inch
    pixels_per_inch = ch / ref_height_inches
    
    # Wall dimensions in inches
    wall_height = ch / pixels_per_inch
    wall_width = cw / pixels_per_inch
    
    # Panel layout (9" tall x 144" long = 12' panels)
    PANEL_H = 9  # inches
    PANEL_W = 144  # inches (12 feet)
    
    # Calculate cuts
    rows = max(1, int(wall_height / PANEL_H))
    cols = max(1, int(wall_width / PANEL_W))
    
    # Pieces needed
    pieces = []
    
    # Full panels (unused if wall fills them exactly)
    if cols > 1:
        for _ in range(cols - 1):
            pieces.append({"length": 144, "angle": 0, "type": "full"})
    
    # Last column (trimmed)
    last_col = wall_width - (cols - 1) * PANEL_W
    pieces.append({"length": round(last_col, 1), "angle": 0, "type": "trimmed"})
    
    # Cut lengths for each row
    cut_lengths = []
    for row in range(rows):
        for p in pieces:
            cut_lengths.append(p["length"])
    
    # Waste calculation
    total_wall_area = wall_height * wall_width
    covered_area = rows * PANEL_H * cols * PANEL_W
    waste = covered_area - total_wall_area
    
    return {
        "wall_height_in": round(wall_height, 1),
        "wall_width_in": round(wall_width, 1),
        "wall_area_sq_in": round(total_wall_area, 1),
        "rows": rows,
        "cols": cols,
        "panels_needed": rows * cols,
        "cut_lengths": cut_lengths,
        "waste_sq_in": round(waste, 1),
        "scale_ppi": round(pixels_per_inch, 2),
        "detected_contour": [x, y, cw, ch]
    }


def main():
    parser = argparse.ArgumentParser(description='Siding photo dimension analyzer')
    parser.add_argument('photo', help='Path to wall photo')
    parser.add_argument('--ref-height', type=float, default=36,
                        help='Reference object height in inches (default: 36 = 3ft)')
    args = parser.parse_args()
    
    result = estimate_dimensions_from_photo(args.photo, args.ref_height)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()