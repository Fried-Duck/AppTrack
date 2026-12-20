from datetime import date

STATUSES = ("Interested", "Applied", "Interviewing", "Offer", "Rejected", "Expired")


class Application:
    def __init__(self, company: str, position: str, url="",
                 location="", date_applied=None, deadline=None,
                 status="Interested", notes="", id=None):
        if not company.strip() or not position.strip():
            raise ValueError("Company and position are required")
        if status not in STATUSES:
            raise ValueError(f"Status must be one of {STATUSES}, got {status!r}")

        self.company = company
        self.position = position
        self.status = status
        self.date_applied = date_applied or date.today()
        self.url = url
        self.location = location
        self.notes = notes
        self.deadline = deadline
        self.id = id

    def __repr__(self):
        return (f"Application(company={self.company!r}, "
                f"position={self.position!r}, status={self.status!r})")

    def is_active(self):
        return self.status in ("Interested", "Applied", "Interviewing")

    def to_dict(self):
        return {
            "Company": self.company,
            "Position": self.position,
            "Status": self.status,
            "URL": self.url,
            "Location": self.location,
            "DateApplied": self.date_applied,
            "Deadline": self.deadline,
            "Notes": self.notes
        }
