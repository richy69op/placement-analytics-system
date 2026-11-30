-- schema.sql
-- Step 1: Database Setup for Placement Analytics System

-- Create the database (only if it doesn't already exist)
CREATE DATABASE IF NOT EXISTS placement_db;
USE placement_db;

-- Drop the table first if you want a clean re-run (safe for a student project)
DROP TABLE IF EXISTS student_records;

-- Create the table
CREATE TABLE student_records (
    student_id      INT AUTO_INCREMENT PRIMARY KEY,
    branch          VARCHAR(20)   NOT NULL,      -- e.g. CSE, ECE, MECH, CIVIL, IT
    cgpa            DECIMAL(3,2)  NOT NULL,       -- e.g. 8.25
    dsa_score       INT           NOT NULL,       -- 0 to 100
    projects        INT           NOT NULL,       -- number of projects completed
    internships     INT           NOT NULL,       -- number of internships done
    placed          VARCHAR(3)    NOT NULL        -- 'Yes' or 'No'
);

-- Insert dummy data (50 sample students)
INSERT INTO student_records (branch, cgpa, dsa_score, projects, internships, placed) VALUES
('CSE', 8.9, 85, 4, 2, 'Yes'),
('CSE', 7.2, 60, 2, 1, 'Yes'),
('CSE', 6.1, 40, 1, 0, 'No'),
('ECE', 8.1, 55, 3, 1, 'Yes'),
('ECE', 5.9, 30, 1, 0, 'No'),
('MECH', 6.5, 45, 2, 0, 'No'),
('MECH', 7.8, 65, 3, 1, 'Yes'),
('CIVIL', 6.0, 35, 1, 0, 'No'),
('CIVIL', 7.0, 50, 2, 1, 'Yes'),
('IT', 9.1, 90, 5, 2, 'Yes'),
('IT', 6.8, 48, 2, 0, 'No'),
('CSE', 9.3, 92, 5, 3, 'Yes'),
('CSE', 5.5, 25, 0, 0, 'No'),
('ECE', 7.5, 58, 2, 1, 'Yes'),
('ECE', 6.3, 38, 1, 0, 'No'),
('MECH', 8.0, 62, 3, 1, 'Yes'),
('MECH', 5.8, 28, 1, 0, 'No'),
('CIVIL', 7.9, 60, 3, 1, 'Yes'),
('CIVIL', 6.2, 33, 1, 0, 'No'),
('IT', 8.4, 75, 4, 2, 'Yes'),
('IT', 6.0, 40, 1, 0, 'No'),
('CSE', 7.6, 66, 3, 1, 'Yes'),
('CSE', 6.4, 42, 1, 0, 'No'),
('ECE', 8.8, 80, 4, 2, 'Yes'),
('ECE', 5.7, 27, 0, 0, 'No'),
('MECH', 7.3, 55, 2, 1, 'Yes'),
('MECH', 6.6, 44, 1, 0, 'No'),
('CIVIL', 8.2, 68, 3, 1, 'Yes'),
('CIVIL', 5.6, 26, 0, 0, 'No'),
('IT', 9.0, 88, 5, 2, 'Yes'),
('IT', 6.5, 41, 1, 0, 'No'),
('CSE', 8.5, 78, 4, 2, 'Yes'),
('CSE', 6.0, 35, 1, 0, 'No'),
('ECE', 7.1, 52, 2, 1, 'Yes'),
('ECE', 6.4, 39, 1, 0, 'No'),
('MECH', 8.6, 82, 4, 2, 'Yes'),
('MECH', 5.9, 30, 0, 0, 'No'),
('CIVIL', 7.4, 57, 2, 1, 'Yes'),
('CIVIL', 6.1, 34, 1, 0, 'No'),
('IT', 8.9, 84, 4, 2, 'Yes'),
('IT', 6.3, 37, 1, 0, 'No'),
('CSE', 7.9, 70, 3, 1, 'Yes'),
('CSE', 5.4, 22, 0, 0, 'No'),
('ECE', 8.3, 72, 3, 2, 'Yes'),
('ECE', 6.7, 46, 1, 0, 'No'),
('MECH', 7.7, 61, 3, 1, 'Yes'),
('MECH', 6.2, 36, 1, 0, 'No'),
('CIVIL', 8.7, 79, 4, 2, 'Yes'),
('CIVIL', 5.3, 20, 0, 0, 'No'),
('IT', 7.8, 64, 3, 1, 'Yes'),
('IT', 6.9, 47, 2, 0, 'No');

-- Quick sanity check
SELECT COUNT(*) AS total_rows FROM student_records;
SELECT * FROM student_records LIMIT 5;
