from datetime import date, datetime
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, HttpUrl
from pydantic.alias_generators import to_camel

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

class DeadlineKind(StrEnum):
    DATE = "Date"
    ROLLING = "Rolling"
    UNSPECIFIED = "Unspecified"

class ScrapeRequest(CamelModel):
    url: HttpUrl

class ExtractRequest(CamelModel):
    url: HttpUrl
    html: str

class ExtractedPost(CamelModel):
    header: str | None = None
    role: str | None = None
    company: str | None = None
    body: str | None = None            # markdown
    deadline_kind: DeadlineKind = DeadlineKind.UNSPECIFIED
    deadline: date | None = None
    address: str | None = None
    postal_code: str | None = None
    city: str | None = None
    contact_name: str | None = None
    contact_mail: str | None = None
    contact_phone: str | None = None

class ExtractResponse(CamelModel):
    post: ExtractedPost
    extractor_name: str
    extractor_version: str

class ScrapeResponse(ExtractResponse):
    raw_html: str
    final_url: str
    fetched_at: datetime