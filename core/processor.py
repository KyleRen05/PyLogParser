from commonregex import CommonRegex
from typing import List, Dict
import re
from core.customRegexPatterns import CustomRegexPatterns

class PatternExtractor:
    def __init__(self):
        self.supported_types = [
            "emails", "ips", "links", "dates", "phone_numbers", "credit_cards", "hex_colors"
        ]

        self.custom_regex = CustomRegexPatterns()


    # -- TEXT EXTRACTION -- 

    def extract_all(self, text: str) -> Dict[str, List[str]]:
        """ Extracts all known patterns at once """
        parsed = CommonRegex(text)

        raw_dates = self.custom_regex.extract_dates(text)
        raw_phones = self.custom_regex.extract_phones(text)
        raw_links = self.custom_regex.extract_links(text)

        return {
            "emails": self.custom_regex.clean_emails(parsed.emails),
            "ips": self.custom_regex.clean_ips(parsed.ips),
            "links": self.custom_regex.clean_links(raw_links),
            "dates": self.custom_regex.clean_dates(raw_dates),
            "phones": self.custom_regex.clean_phones(raw_phones),
        }

    def extract_single(self, text: str, entity_type: str) -> List[str]:
        all_data = self.extract_all(text)
        normalize_type = entity_type.lower()
        if normalize_type in all_data:
            return all_data[normalize_type]

        raise ValueError(f"Unsupported pattern type: {entity_type}. Choose from {self.supported_types}")
