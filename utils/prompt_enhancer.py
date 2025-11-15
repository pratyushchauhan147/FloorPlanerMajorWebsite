"""
Prompt Enhancement System for Floor Plan Generation
Converts user input into optimized prompts for Stable Diffusion
"""

class PromptEnhancer:
    """Enhances basic prompts into detailed floor plan generation prompts"""
    
    def __init__(self):
        self.architectural_keywords = [
            "architectural drawing",
            "top-down view",
            "floor plan",
            "measurement labels",
            "scale drawing",
            "dimensioned layout",
            "technical drawing style",
            "clean lines",
            "professional blueprint",
            "spatial arrangement"
        ]
        
        self.layout_keywords = [
            "logical flow",
            "natural lighting",
            "efficient layout",
            "practical design",
            "functional spaces",
            "clear room separation",
            "realistic proportions"
        ]
        
        self.style_keywords = [
            "minimalist design",
            "modern aesthetic",
            "contemporary style",
            "clean and organized",
            "well-balanced"
        ]
    
    def enhance(self, base_prompt, num_rooms, num_bathrooms, has_balcony, area_sqft):
        """
        Enhance user prompt with architectural and layout specifications
        
        Args:
            base_prompt: User's original prompt
            num_rooms: Number of rooms
            num_bathrooms: Number of bathrooms
            has_balcony: Boolean for balcony
            area_sqft: Area in square feet
        
        Returns:
            Enhanced prompt string
        """
        
        # Build room description
        room_description = f"{num_rooms} bedrooms, {num_bathrooms} bathroom"
        if num_bathrooms > 1:
            room_description = f"{num_rooms} bedrooms, {num_bathrooms} bathrooms"
        
        # Add balcony if requested
        balcony_text = ", with a balcony or outdoor space" if has_balcony else ""
        
        # Calculate rough room sizes
        area_per_room = area_sqft / (num_rooms + num_bathrooms + 1)  # +1 for common areas
        
        # Build the enhanced prompt
        enhanced_prompt = f"""
Detailed floor plan: {base_prompt}
{room_description}{balcony_text}
Total area approximately {area_sqft} square feet
Average room size approximately {area_per_room:.0f} sq ft

Technical specifications:
- Architectural floor plan drawing
- Top-down overhead view perspective
- Measurement labels and dimensions on walls
- Scale drawing with clear proportions
- Professional blueprint style
- Clean vector-like lines
- All rooms clearly labeled and separated
- Functional layout with logical flow
- Natural lighting considerations shown
- Door and window placements indicated

Style: Professional architectural drawing, minimalist aesthetic, modern design
Quality: High detail, precise layout, clear spatial arrangement
"""
        
        return enhanced_prompt.strip()
