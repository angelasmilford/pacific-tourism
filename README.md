# Pacific Compass

Pacific Compass is a full-stack tourism platform for Fiji, Samoa, and American Samoa. It provides destination information, tourism records, maps, search, and a source-backed assistant.

## Features

- Country and destination pages
- Attractions, accommodations, restaurants, and activities
- PostGIS geographic locations and destination maps
- Destination search
- Source-backed tourism assistant
- PostgreSQL vector search with local embeddings
- Django REST API and React frontend

## Technology stack

- Django and Django REST Framework
- PostgreSQL, PostGIS, and pgvector
- React, TypeScript, and Vite
- Leaflet and React Leaflet
- Docker Compose
- Pandas for processed tourism data

## Project structure

```text
backend/     Django application and API
frontend/    React application
data/        Raw and processed tourism data
database/    PostgreSQL/PostGIS/pgvector image
docs/        Project documentation