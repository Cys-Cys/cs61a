CREATE table newest AS
  SELECT title, titles.year as year
  FROM titles
  ORDER BY titles.year DESC
  LIMIT 10;


CREATE table dog_movies AS 
  SELECT title, character 
  FROM principals, titles
  ON titles.tconst=principals.tconst
  WHERE character like "%dog%";


CREATE table leads AS 
  SELECT name, COUNT(tconst) AS lead_roles
  FROM principals, names
  ON principals.nconst=names.nconst
  WHERE ordering = 1
  GROUP BY names.nconst
  HAVING COUNT(tconst) > 10;


CREATE table long_movies AS 
  SELECT (year / 10 * 10) || "s" AS decade, COUNT(year / 10) AS count
  FROM titles
  WHERE runtime > 180
  GROUP BY (year / 10);

