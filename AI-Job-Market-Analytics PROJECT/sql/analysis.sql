USE ai_job_market;

-- Total Jobs
SELECT COUNT(*) AS Total_Jobs
FROM jobs;

-- Top Hiring Companies
SELECT company_name, COUNT(*) AS Total_Jobs
FROM jobs
GROUP BY company_name
ORDER BY Total_Jobs DESC
LIMIT 10;

-- Top Hiring Locations
SELECT location, COUNT(*) AS Total_Jobs
FROM jobs
GROUP BY location
ORDER BY Total_Jobs DESC
LIMIT 10;

-- Top Industries
SELECT industry, COUNT(*) AS Total_Jobs
FROM jobs
GROUP BY industry
ORDER BY Total_Jobs DESC
LIMIT 10;

-- Top Sectors
SELECT sector, COUNT(*) AS Total_Jobs
FROM jobs
GROUP BY sector
ORDER BY Total_Jobs DESC
LIMIT 10;

-- Highest Rated Companies
SELECT company_name, ROUND(AVG(rating),2) AS Average_Rating
FROM jobs
WHERE rating > 0
GROUP BY company_name
ORDER BY Average_Rating DESC
LIMIT 10;

-- Easy Apply Jobs
SELECT easy_apply, COUNT(*) AS Total_Jobs
FROM jobs
GROUP BY easy_apply;

-- Company Size Analysis
SELECT company_size, COUNT(*) AS Total_Companies
FROM jobs
GROUP BY company_size
ORDER BY Total_Companies DESC;

-- Revenue Analysis
SELECT revenue, COUNT(*) AS Total_Companies
FROM jobs
GROUP BY revenue
ORDER BY Total_Companies DESC;