from collections import Counter
from typing import List

def majority_vote(answers: List[str]) -> str:
    """
    answers = ["A", "B", "B", "C"]
    returns -> "B"
    """
    if not answers:
        return "A"  # fallback

    count = Counter(answers)
    return count.most_common(1)[0][0]
