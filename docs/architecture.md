# Pacific Island Tourism Platform Architecture

## 1. Document Status

- Status: Initial architecture draft
- Project: Pacific Island Tourism Platform
- MVP countries: Fiji, Samoa, and American Samoa
- Primary users: Travelers and tourism organizations
- Development scope: 14 weeks and 126 hours

This document describes the planned technical architecture for the platform. It may be updated as implementation decisions are finalized.

## 2. System Overview

The platform will provide tourism information, statistics, dashboards, destination discovery, search, maps, and a source-cited AI assistant.

The application will use a React frontend, a Django REST API, and a PostgreSQL database with spatial and vector-search capabilities.

```mermaid
flowchart TD
    Users["Travelers and tourism organizations"] --> Frontend["React + TypeScript frontend"]
    Frontend --> API["Django REST API"]
    API --> Database[("PostgreSQL + PostGIS + pgvector")]
    API --> Jobs["Celery + Redis background jobs"]
    Jobs --> Imports["Python + Pandas data imports"]
    API --> Assistant["Source-based AI assistant"]
    Assistant --> Database