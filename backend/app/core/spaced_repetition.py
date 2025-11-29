from datetime import datetime, timedelta
from typing import Tuple

class SpacedRepetition:
    """
    Implementation of SuperMemo-2 (SM-2) algorithm.
    """
    
    @staticmethod
    def calculate_next_review(
        quality: int, 
        last_interval: float, 
        last_ease_factor: float, 
        last_box: int
    ) -> Tuple[float, float, int]:
        """
        Calculate next review interval, ease factor, and box/repetition number.
        
        :param quality: 0-5 rating (0=blackout, 5=perfect)
        :param last_interval: Previous interval in days
        :param last_ease_factor: Previous ease factor
        :param last_box: Previous repetition number (n)
        :return: (next_interval, next_ease_factor, next_box)
        """
        
        if quality < 3:
            # If quality is poor, reset interval and box
            return 1.0, last_ease_factor, 0
        
        # Update repetition number
        next_box = last_box + 1
        
        # Calculate Ease Factor
        # EF' = EF + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
        next_ease_factor = last_ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
        if next_ease_factor < 1.3:
            next_ease_factor = 1.3
            
        # Calculate Interval
        if next_box == 1:
            next_interval = 1.0
        elif next_box == 2:
            next_interval = 6.0
        else:
            next_interval = last_interval * next_ease_factor
            
        return next_interval, next_ease_factor, next_box

spaced_repetition = SpacedRepetition()
