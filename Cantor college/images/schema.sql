CREATE DATABASE IF NOT EXISTS cantor_college;
USE cantor_college;

CREATE TABLE courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL
);

INSERT INTO courses (name, department) VALUES
('BSc Computer Science', 'Computing'),
('BSc Software Engineering', 'Computing'),
('BSc Cyber Security', 'Computing'),
('BA Business Management', 'Business'),
('BA Marketing', 'Business'),
('BA Graphic Design', 'Creative Media');
