# Task 1.2 - calculate_impressions() Implementation

## **Method Code for calculation_service.py**

Add this method to the CalculationService class after calculate_plates():

```python
    def calculate_impressions(self, sheets_to_print: int, colors_config: str) -> Dict[str, Any]:
        """
        Calculate the number of impressions in thousands for a print job.
        
        Args:
            sheets_to_print: Total sheets to print
            colors_config: Color configuration (e.g., "4/4", "4/1", "1/1")
            
        Returns:
            Dictionary with impressions count and breakdown
        """
        # Parse colors configuration
        colors_front, colors_back = self._parse_colors(colors_config)
        
        # Calculate total impressions
        # Impressions = sheets × colors per side
        impressions_front = sheets_to_print * colors_front
        impressions_back = sheets_to_print * colors_back
        total_impressions = impressions_front + impressions_back
        
        # Convert to thousands for industry standard
        thousands_front = impressions_front / 1000
        thousands_back = impressions_back / 1000
        total_thousands = total_impressions / 1000
        
        return {
            "total_sheets": sheets_to_print,
            "colors_front": colors_front,
            "colors_back": colors_back,
            "impressions_front": impressions_front,
            "impressions_back": impressions_back,
            "total_impressions": total_impressions,
            "thousands_front": thousands_front,
            "thousands_back": thousands_back,
            "total_thousands": total_thousands
        }
```

## **Usage Example**
```python
# Calculate impressions for 2,000 magazines with 16 pages each
# 2,000 copies × 16 pages = 32,000 sheets to print
impressions = calculation_service.calculate_impressions(32000, "4/4")
# Returns: {
#   "total_sheets": 32000,
#   "colors_front": 4,
#   "colors_back": 4,
#   "impressions_front": 128000,
#   "impressions_back": 128000,
#   "total_impressions": 256000,
#   "thousands_front": 128.0,
#   "thousands_back": 128.0,
#   "total_thousands": 256.0
# }
```

## **Industry Standards**
- **Impressions** = sheets × colors per side
- **Thousands** = impressions ÷ 1000 (industry standard unit)
- **4/4 colors** = 4 colors front + 4 colors back = 8 total impressions per sheet