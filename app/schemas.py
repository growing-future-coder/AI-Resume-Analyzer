"""Pydantic schemas for structured resume output."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ContactInfo(BaseModel):
    email: str | None = Field(default=None, description="Candidate email")
    phone: str | None = Field(default=None, description="Candidate phone number")
    location: str | None = Field(default=None, description="Candidate location")
    linkedin: str | None = Field(default=None, description="LinkedIn URL")
    github: str | None = Field(default=None, description="GitHub URL")


class ExperienceItem(BaseModel):
    company: str = Field(description="Company name")
    role: str = Field(description="Role or title")
    start_date: str | None = Field(default=None, description="Employment start date")
    end_date: str | None = Field(default=None, description="Employment end date")
    highlights: list[str] = Field(default_factory=list, description="Key accomplishments")


class EducationItem(BaseModel):
    school: str = Field(description="School or university")
    degree: str | None = Field(default=None, description="Degree name")
    field_of_study: str | None = Field(default=None, description="Major or specialization")
    graduation_year: str | None = Field(default=None, description="Graduation year")


class ResumeData(BaseModel):
    full_name: str | None = Field(default=None, description="Candidate full name")
    summary: str | None = Field(default=None, description="Professional summary")
    contact: ContactInfo = Field(default_factory=ContactInfo)
    skills: list[str] = Field(default_factory=list)
    experience: list[ExperienceItem] = Field(default_factory=list)
    education: list[EducationItem] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
