"""Health check schemas"""
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response schema for health check endpoint"""

    status: str = Field(..., description="Application status")
    database: str = Field(..., description="Database connection status")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "database": "healthy",
            }
        }
