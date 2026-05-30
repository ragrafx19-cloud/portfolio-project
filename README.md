MoMA Artworks API – Portfolio Project
This project is a small Flask API that serves artwork and artist data from the MoMA dataset. It runs in Docker, uses PostgreSQL, and is deployed on Azure.

What It Does
Shows artists and artworks through API endpoints
Stores data in a PostgreSQL database
Runs inside Docker containers
Includes a performance index on the database
Deployed to an Azure VM
Database Index Added
To improve filtering by artwork type, I added this index:

sql
CREATE INDEX idx_moma_works_classification ON moma_works(classification);
How to Run
Clone the repo

Run docker-compose up
API runs on port 3000

Endpoints
/artists
/works
/works/classification/<type>

What I Learned
Docker + Flask

Connecting Flask to PostgreSQL
Deploying to Azure
Using indexes to improve performance

New -> I added a /tweets/search API endpoint that allows users to filter tweets by keyword.
This improves usability and demonstrates dynamic SQL filtering in Flask.
This feature was added during Project Week as required.
