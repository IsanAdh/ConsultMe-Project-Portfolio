"""Illustrative search/filter example with fictional profiles.

Created for this portfolio; it is not copied from the production project,
and it is not a collaborative-filtering or machine-learning engine.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Expert:
    label: str
    domain: str
    languages: tuple[str, ...]
    district: str
    rating: float

def find_experts(experts, *, domain, language, district=None):
    """Return matching fictional experts, ordered by rating."""
    def matches(expert):
        return (
            expert.domain.casefold() == domain.casefold()
            and language.casefold() in {x.casefold() for x in expert.languages}
            and (district is None or expert.district.casefold() == district.casefold())
        )
    return sorted((e for e in experts if matches(e)), key=lambda e: (-e.rating, e.label))

if __name__ == "__main__":
    fictional = [
        Expert("Demo A", "Legal", ("Nepali", "English"), "Chitwan", 4.5),
        Expert("Demo B", "Legal", ("Nepali",), "Chitwan", 4.8),
        Expert("Demo C", "Engineering", ("Nepali",), "Chitwan", 4.9),
    ]
    matches = find_experts(fictional, domain="legal", language="Nepali", district="Chitwan")
    assert [e.label for e in matches] == ["Demo B", "Demo A"]
    for expert in matches:
        print(f"{expert.label}: {expert.rating}")
