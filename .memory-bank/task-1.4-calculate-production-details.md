# Task 1.4 - calculate_production_details() Implementation

## **Master Method Code for calculation_service.py**

Add this method to the CalculationService class after calculate_changes():

```python
    def calculate_production_details(
        self, 
        quote_data: Dict[str, Any],
        sheets_to_print: int,
        sheets_needed: int
    ) -> Dict[str, Any]:
        """
        Calculate complete production details for a quote.
        
        Args:
            quote_data: Quote data containing quantity, pages, colors, etc.
            sheets_to_print: Sheets to print (without waste)
            sheets_needed: Sheets to purchase (with waste)
            
        Returns:
            Complete production details object
        """
        quantity = quote_data.get('quantity', 0)
        pages = quote_data.get('pages', 0)
        colors = quote_data.get('colors', '4/4')
        
        # Calculate cover details (first 4 pages)
        cover_pages = min(pages, 4)
        cover_plates = self.calculate_plates(colors, cover_pages, "cover")
        cover_impressions = self.calculate_impressions(sheets_to_print, colors)
        cover_changes = self.calculate_changes(sheets_to_print, colors, "cover")
        
        # Calculate interior details (remaining pages)
        interior_pages = max(0, pages - 4)
        interior_plates = self.calculate_plates(colors, interior_pages, "interior")
        interior_impressions = self.calculate_impressions(sheets_to_print, colors)
        interior_changes = self.calculate_changes(sheets_to_print, colors, "interior")
        
        # Calculate totals
        total_plates = cover_plates['plates_count'] + interior_plates['plates_count']
        total_impressions = cover_impressions['total_thousands'] + interior_impressions['total_thousands']
        total_changes = cover_changes['total_changes'] + interior_changes['total_changes']
        total_change_cost = cover_changes['total_change_cost'] + interior_changes['total_change_cost']
        
        return {
            "sheet_layout": {
                "pages_per_sheet": 8,  # Standard for 16-page signatures
                "layout_efficiency": 85.0,  # Industry standard
                "sheets_to_print": sheets_to_print,
                "sheets_to_buy": sheets_needed,
                "waste_sheets": sheets_needed - sheets_to_print,
                "waste_percentage": ((sheets_needed - sheets_to_print) / sheets_to_print * 100) if sheets_to_print > 0 else 0
            },
            "plates": {
                "cover": cover_plates,
                "interior": interior_plates,
                "total": total_plates
            },
            "impressions": {
                "cover": cover_impressions,
                "interior": interior_impressions,
                "total_thousands": total_impressions
            },
            "changes": {
                "cover": cover_changes,
                "interior": interior_changes,
                "total_changes": total_changes,
                "total_change_cost": total_change_cost
            },
            "summary": {
                "quantity": quantity,
                "total_pages": pages,
                "colors_config": colors,
                "total_plates": total_plates,
                "total_impressions_thousands": total_impressions,
                "total_change_cost": total_change_cost
            }
        }
```

## **Usage Example**
```python
# Calculate complete production details for 2,000 magazines
quote_data = {
    'quantity': 2000,
    'pages': 16,
    'colors': '4/4'
}

# Assume 32,000 sheets to print, 33,600 sheets to buy (5% waste)
details = calculation_service.calculate_production_details(
    quote_data, 
    sheets_to_print=32000, 
    sheets_needed=33600
)

# Returns complete production details object with:
# - Sheet layout calculations
# - Plates for cover and interior
# - Impressions in thousands
# - Plate changes and costs
# - Summary totals
```

## **Integration Notes**
- Combines all 3 previous methods (plates, impressions, changes)
- Returns structured data ready for frontend consumption
- Includes industry-standard calculations
- Handles both cover and interior sections automatically