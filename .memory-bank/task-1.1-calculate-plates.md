# Task 1.1 - calculate_plates() Implementation

## **Method Code for calculation_service.py**

Add this method to the CalculationService class:

```python
    def calculate_plates(self, colors_config: str, total_pages: int, section: str) -> Dict[str, Any]:
        """
        Calculate the number of plates needed for a print job section.
        
        Args:
            colors_config: Color configuration (e.g., "4/4", "4/1", "1/1")
            total_pages: Total pages in the section
            section: Section type ("cover" or "interior")
            
        Returns:
            Dictionary with plates count and configuration details
        """
        # Parse colors configuration
        colors_front, colors_back = self._parse_colors(colors_config)
        
        # Calculate plates based on section type
        if section == "cover":
            # Cover typically has 4 pages (front/back cover)
            pages = min(total_pages, 4)
            plates_per_side = colors_front
            total_sides = 2  # Front and back
            
            plates_count = plates_per_side * total_sides
            
            return {
                "section": section,
                "colors_front": colors_front,
                "colors_back": colors_back,
                "plates_count": plates_count,
                "pages": pages,
                "faces": total_sides
            }
        
        elif section == "interior":
            # Interior pages - calculate based on signatures
            pages_per_signature = 16  # Standard signature size
            signatures = ceil(total_pages / pages_per_signature)
            
            # Each signature has front and back
            plates_per_signature = colors_front + colors_back
            total_plates = plates_per_signature * signatures
            
            return {
                "section": section,
                "colors_front": colors_front,
                "colors_back": colors_back,
                "plates_count": total_plates,
                "signatures": signatures,
                "pages_per_signature": pages_per_signature,
                "faces": signatures * 2
            }
        
        else:
            return {
                "section": section,
                "colors_front": colors_front,
                "colors_back": colors_back,
                "plates_count": 0,
                "error": "Invalid section type"
            }
```

## **Usage Example**
```python
# Calculate plates for cover
plates = calculation_service.calculate_plates("4/4", 4, "cover")
# Returns: {"section": "cover", "colors_front": 4, "colors_back": 4, "plates_count": 8, ...}

# Calculate plates for interior
plates = calculation_service.calculate_plates("4/4", 64, "interior") 
# Returns: {"section": "interior", "colors_front": 4, "colors_back": 4, "plates_count": 32, ...}
```

## **Integration Notes**
- Uses existing `_parse_colors()` helper method
- Returns structured data for frontend consumption
- Handles both cover and interior sections
- Includes signature calculation for interior pages