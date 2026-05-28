MoMA Artworks API – Portfolio Project
This project is a small Flask API that serves artwork and artist data from the MoMA (Museum of Modern Art) dataset. It runs in Docker, uses PostgreSQL for the database, and is deployed on Azure.

What This Project Does
Provides API endpoints to view artists and artworks

Stores data in a PostgreSQL database

Runs inside Docker containers

Includes a performance improvement using a database index

Deployed to a cloud server so it can be accessed online

Database
The project uses two tables:

moma_artists – information about artists

moma_works – information about artworks

Index Added (Performance Requirement)
To speed up queries that filter artworks by type, I added this index:

In sql
CREATE INDEX idx_moma_works_classification ON moma_works(classification);
This helps when searching for things like “Paintings”, “Sculpture”, etc.

How to Run It
Clone the repo

Run docker-compose up

The API becomes available on port 3000

API Endpoints
Examples of available routes:

/artists – list of artists

/works – list of artworks

/works/classification/<type> – filter by artwork type

Deployment
The project is deployed on an Azure VM using Docker.
Screenshots of the deployment are included in the repo.

What I Learned
How to build and run a Flask API

How to use Docker and Docker Compose

How to connect Flask to PostgreSQL

How to deploy a containerized app to the cloud

How indexing improves database performance

Screenshots
Deployment screenshots are included in the migrations/cloud-deployment-screenshots folder.
