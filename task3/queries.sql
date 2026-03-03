-- Insert students
INSERT INTO Student (StudentID, StudentName, Email) VALUES
(1, 'Asha', 'asha@email.com'),
(2, 'Bikash', 'bikash@email.com'),
(3, 'Nisha', 'nisha@email.com'),
(4, 'Rohan', 'rohan@email.com'),
(5, 'Suman', 'suman@email.com'),
(6, 'Pooja', 'pooja@email.com'),
(7, 'Aman', 'aman@email.com');

-- Insert clubs
INSERT INTO Club (ClubID, ClubName, ClubRoom, ClubMentor) VALUES
('C001', 'Music Club', 'R101', 'Mr. Raman'),
('C002', 'Sports Club', 'R202', 'Ms. Sita'),
('C003', 'Drama Club', 'R303', 'Mr. Kiran'),
('C004', 'Coding Club', 'Lab1', 'Mr. Anil');

-- Insert memberships
INSERT INTO Membership (StudentID, ClubID, JoinDate) VALUES
(1, 'C001', '2024-01-10'),
(2, 'C002', '2024-01-12'),
(1, 'C002', '2024-01-15'),
(3, 'C001', '2024-01-20'),
(4, 'C003', '2024-01-18'),
(5, 'C001', '2024-01-22'),
(2, 'C003', '2024-01-25'),
(6, 'C002', '2024-01-27'),
(3, 'C004', '2024-01-28'),
(7, 'C004', '2024-01-30');

-- Insert one new student
INSERT INTO Student (StudentID, StudentName, Email)
VALUES (8, 'Kriti', 'kriti@email.com');

-- Insert one new club
INSERT INTO Club (ClubID, ClubName, ClubRoom, ClubMentor)
VALUES ('C005', 'Robotics Club', 'Lab2', 'Ms. Neha');

-- Display all students
SELECT * FROM Student;

-- Display all clubs
SELECT * FROM Club;

-- JOIN query
SELECT
    s.StudentName,
    c.ClubName,
    m.JoinDate
FROM Membership m
INNER JOIN Student s ON m.StudentID = s.StudentID
INNER JOIN Club c ON m.ClubID = c.ClubID
ORDER BY m.JoinDate;