CREATE TABLE projects (
  id INT PRIMARY KEY,
  tenant_id INT NOT NULL,
  name TEXT NOT NULL,
  UNIQUE (tenant_id, name)
);
CREATE TABLE runs (
  id INT PRIMARY KEY,
  project_id INT NOT NULL REFERENCES projects(id),
  status TEXT NOT NULL CHECK (status IN ('passed','failed')),
  coverage INT NOT NULL CHECK (coverage BETWEEN 0 AND 100)
);
INSERT INTO projects VALUES
(1,10,'Vision'),(2,10,'API'),(3,10,'Web'),(4,20,'Vision');
INSERT INTO runs VALUES
(1,1,'passed',90),(2,1,'failed',60),(3,2,'passed',80),
(4,2,'passed',90),(5,4,'failed',20);
SELECT p.name, r.coverage
FROM projects p JOIN runs r ON r.project_id=p.id
WHERE p.tenant_id=10 AND r.status='failed';
SELECT p.name, COUNT(r.id) AS total
FROM projects p LEFT JOIN runs r ON r.project_id=p.id
WHERE p.tenant_id=10 GROUP BY p.id,p.name ORDER BY p.id;
SELECT p.name FROM projects p WHERE p.tenant_id=10
AND NOT EXISTS (SELECT 1 FROM runs r WHERE r.project_id=p.id);
SELECT p.name, AVG(r.coverage) AS avg_coverage
FROM projects p JOIN runs r ON r.project_id=p.id
WHERE p.tenant_id=10 GROUP BY p.id,p.name HAVING AVG(r.coverage)>=80;
WITH scoped AS (
SELECT r.* FROM runs r JOIN projects p ON p.id=r.project_id
WHERE p.tenant_id=10)
SELECT id,coverage FROM scoped WHERE coverage>(SELECT AVG(coverage) FROM scoped) ORDER BY id;
SELECT DISTINCT r.coverage FROM runs r
JOIN projects p ON p.id=r.project_id WHERE p.tenant_id=10
ORDER BY r.coverage DESC LIMIT 1 OFFSET 1;
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE r.status='passed') /
NULLIF(COUNT(*),0), 2) AS pass_rate
FROM runs r JOIN projects p ON p.id=r.project_id WHERE p.tenant_id=10;
WITH ranked AS (
  SELECT p.name, r.id, r.status,
         ROW_NUMBER() OVER (PARTITION BY p.id ORDER BY r.id DESC) AS rn
  FROM projects p JOIN runs r ON r.project_id=p.id
  WHERE p.tenant_id=10
)
SELECT name,id,status FROM ranked WHERE rn=1 ORDER BY id;
SELECT p.name, COUNT(r.id) AS failures
FROM projects p LEFT JOIN runs r
ON r.project_id=p.id AND r.status='failed'
WHERE p.tenant_id=10 GROUP BY p.id,p.name ORDER BY p.id;
