# Task 1.3 - calculate_changes() Implementation

## **Method Code for calculation_service.py**

Add this method to the CalculationService class after calculate_impressions():

```python
    def calculate_changes(self, sheets_to_print: int, colors_config: str, section: str) -> Dict[str, Any]:
        """
        Calculate the number of plate changes needed during production.
        
        Args:
            sheets_to_print: Total sheets to print
            colors_config: Color configuration (e.g., "4/4", "4/1", "1/1")
            section: Section type ("cover" or "interior")
            
        Returns:
            Dictionary with changes count and cost breakdown
        """
        # Parse colors configuration
        colors_front, colors_back = self._parse_colors(colors_config)
        
        # Industry standard: changes needed every 5,000 sheets per color
        # This is a simplified calculation - real implementation may vary
        
        if sheets_to_print <= 0:
            return {
                "section": section,
                "sheets_to_print": sheets_to_print,
                "changes_front": 0,
                "changes_back": 0,
                "total_changes": 0,
                "cost_per_change": 0.0,
                "total_change_cost": 0.0
            }
        
        # Calculate changes based on sheets and colors
        changes_per_color = max(1, sheets_to_print / 5000)
        
        # Front changes
        changes_front = ceil(changes_per_color * colors_front)
        
        # Back changes  
        changes_back = ceil(changes_per_color * colors_back)
        
        # Total changes
        total_changes = changes_front + changes_back
        
        # Cost per change (industry standard)
        cost_per_change = 50.0  # MXN per change
        total_change_cost = total_changes * cost_per_change
        
        return {
            "section": section,
            "sheets_to_print": sheets_to_print,
            "colors_front": colors_front,
            "colors_back": colors_back,
            "changes_front": changes_front,
            "changes_back": changes_back,
            "total_changes": total_changes,
            "cost_per_change": cost_per_change,
            "total_change_cost": total_change_cost,
            "changes_per_5000_sheets": changes_per_color
        }
```

## **Usage Example**
```python
# Calculate changes for 2,000 magazines with 16 pages each
# 32,000 sheets to print, 4/4 colors
changes = calculation_service.calculate_changes(32000, "4/4", "interior")
# Returns: {
#   "section": "interior",
#   "sheets_to_print": 32000,
#   "colors_front": 4,
#   "colors_back": 4,
#   "changes_front": 26,
#   "changes_back": 26,
#   "total_changes": 52,
#   "cost_per_change": 50.0,
#   "total_change_cost": 2600.0,
#   "changes_per_5000_sheets": 6.4
# }
```

## **Industry Standards**
- **Changes per 5,000 sheets** = industry standard for plate changes
- **Cost per change** = 50 MXN (adjustable based on complexity)
- **Total changes** = colors × (sheets ÷ 5000)
- **Rounded up** to ensure adequate changes for quality