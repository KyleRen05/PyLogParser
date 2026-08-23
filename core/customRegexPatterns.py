import re
from typing import List, Dict
from commonregex import CommonRegex

class CustomRegexPatterns:
    def __init__(self):
        self.date_pattern = re.compile(r"\b\d{4}[-/.]\d{2}[-/.]\d{2}\b")
        self.phone_pattern = re.compile(
            r"(?:\+?\d{1,3}[-.\t ]?)?(?:\(?\d{2,4}\)?[-.\t ]?)?\d{3,4}[-.\t ]?\d{4}(?:[\t ]*(?:ext\.?|x|extension)[\t ]*\d{1,5})?", 
            re.IGNORECASE 
        )
        self.email_clean_pattern = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9._]+\.[a-zA-Z]{2,}")

        self.link_clean_pattern = re.compile(r"https?://[^\s<>\"']+")

    # -- CUSTOM EXTRACTION --
    def extract_dates(self, text: str) -> List[str]:
        return self.date_pattern.findall(text)

    def extract_phones(self, text: str) -> List[str]:
        return self.phone_pattern.findall(text)

    def extract_links(self, text: str) -> List[str]:
        return self.link_clean_pattern.findall(text)

    # -- SANITIZE METHODS --
    def clean_emails(self, emails: List[str]) -> List[str]:
        cleaned = []
        for email in emails:
            match = self.email_clean_pattern.search(email)
            if match:
                cleaned.append(match.group(0))
        return list(dict.fromkeys(cleaned))

    def clean_links(self, links: List[str]) -> List[str]:
        cleaned = [link.strip() for link in links if link.startswith(("http://", "https://"))]
        return list(dict.fromkeys(cleaned))

    def clean_ips(self, ips: List[str]) -> List[str]:
        return list(dict.fromkeys(ips))

    def clean_phones(self, phones: List[str]) -> List[str]:
        cleaned = [phone.strip() for phone in phones if len(phone.strip()) >= 7]
        return list(dict.fromkeys(cleaned))

    def clean_dates(self, dates: List[str]) -> List[str]:
        return list(dict.fromkeys(dates))