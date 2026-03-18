CREATE TABLE pizzas (name TEXT, open INTEGER, close INTEGER);

INSERT INTO pizzas VALUES
("Artichoke", 12, 15),
("La Val's", 11, 22),
("Sliver", 11, 20),
("Cheeseboard", 16, 23),
("Emilia's", 13, 18);

CREATE TABLE meals (meal TEXT, time INTEGER);

INSERT INTO meals VALUES
("breakfast", 11),
("lunch", 13),
("dinner", 19),
("snack", 22);

-- Q1: Open Early
-- Pizza places that open before 1pm in alphabetical order
SELECT name
FROM pizzas
WHERE open < 13 AND close >=13
ORDER BY name DESC;

-- Q2: Study Session
-- Pizza places and the duration of a study break that ends at 14 o'clock
SELECT name, MAX(14 - open, 0) AS duration
FROM pizzas
ORDER BY duration DESC;

-- Q3: Late Night Snack
-- Pizza places that are open for late-night-snack time and when they close
SELECT pizzas.name || " closes at " || pizzas.close AS status
FROM pizzas, meals
WHERE pizzas.close >= meals.time AND meals.meal="snack";

-- Q4: Double Pizza
-- Two meals at thesameplace
SELECT one.meal AS first, two.meal AS second, name
FROM meals AS one, meals AS two, pizzas
WHERE two.time - one.time > 6 AND pizzas.open <= one.time AND pizzas.close >= two.time;


CREATE TABLE finals AS
SELECT "RSF" AS hall, "61A" as course UNION
SELECT "Wheeler"    , "61A"           UNION
SELECT "Pimentel"   , "61A"           UNION 
SELECT "Li Ka Shing", "61A"           UNION
SELECT "RSF"        , "61B"           UNION
SELECT "Wheeler"    , "61B"           UNION
SELECT "Morgan"     , "61B"           UNION
SELECT "Wheeler"    , "61C"           UNION
SELECT "Pimentel"   , "61C"           UNION
SELECT "Soda 306"   , "10"            UNION
SELECT "RSF"        , "70";

CREATE TABLE sizes AS
SELECT "RSF" AS room, 900 as seats    UNION
SELECT "Wheeler"    , 700             UNION
SELECT "Pimentel"   , 500             UNION
SELECT "Li Ka Shing", 300             UNION
SELECT "Morgan"     , 100             UNION
SELECT "Soda 306"   , 80              UNION
SELECT "Soda 310"   , 40              UNION
SELECT "Soda 320"   , 30;

-- Q5:TotalSeats
SELECT course, SUM(sizes.seats) AS total
FROM finals, sizes ON sizes.room=finals.hall
GROUP BY finals.course HAVING COUNT(finals.course) >= 2;

-- Q6: Room Sharing
SELECT f1.course, COUNT(DISTINCT f1.course || f1.hall) AS shared
FROM finals AS f2, finals AS f1 WHERE f2.hall = f1.hall AND f2.course <> f1.course
GROUP BY f1.course;