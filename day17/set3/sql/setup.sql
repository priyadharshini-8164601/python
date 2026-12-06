
CREATE DATABASE LearnerProgressDB;
GO

USE LearnerProgressDB;
GO

CREATE TABLE Learners (
    learner_id INT PRIMARY KEY,
    learner_name VARCHAR(100),
    course VARCHAR(100),
    progress INT CHECK (progress BETWEEN 0 AND 100)
);
GO

INSERT INTO Learners
VALUES
(101, 'Priya', 'Python', 85),
(102, 'Arun', 'SQL', 75),
(103, 'Kumar', 'Java', 90),
(104, 'Divya', 'Python', 60),
(105, 'Ravi', 'MongoDB', 80);
GO

CREATE VIEW vw_learner_progress AS
SELECT
    learner_id,
    learner_name,
    course,
    progress
FROM Learners;
GO

SELECT * FROM vw_learner_progress;
GO
