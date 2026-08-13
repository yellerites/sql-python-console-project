--ALTER TABLE university.student
--ADD phone VARCHAR(20)
--INSERT INTO university.student
--VALUES ('Omar','Arce', 'omar.arce@university.edu', 1, 2,'555-555-555')
/*INSERT INTO university.Enrollment
VALUES (
(SELECT student_id FROM university.student
WHERE email = 'omar.arce@university.edu'), 4001 ,'2022-08-12', 'W' )

UPDATE university.enrollment
SET grade = 'A' 
WHERE section_id = 4001 AND student_id < 1006

SELECT s.student_id, s.first_name, s.last_name, d.dept_name
FROM university.Student s
JOIN university.Department d ON s.dept_id = d.dept_id 

SELECT s.first_name, s.last_name, c.course_code, k.section_no, i.instructor_name
FROM university.Student s
JOIN university.Enrollment e ON s.student_id = e.student_id
JOIN university.section k ON e.section_id = k.section_id 
JOIN university.Course c ON k.course_id = c.course_id
JOIN university.Instructor i ON k.instructor_id = i.instructor_id
WHERE k.term = '2026SP'

SELECT c.course_code, COUNT(e.student_id) AS enrolled
FROM university.Course c 
LEFT JOIN university.Section k ON c.course_id = k.course_id AND k.term = '2026SP'
LEFT JOIN university.Enrollment e ON k.section_id = e.section_id 
GROUP BY c.course_code

SELECT c.course_code AS course, preq.course_code as prereq
FROM university.Course c 
JOIN university.Prerequisite p ON c.course_id = p.course_id 
JOIN university.course preq ON p.prereq_course_id = preq.course_id  

SELECT d.dept_name, COUNT(s.student_id) AS students
FROM university.Department d
JOIN university.Student s ON d.dept_id = s.dept_id 
GROUP BY d.dept_name 
HAVING COUNT(s.student_id) > 2
*/
SELECT s.first_name, s.last_name
FROM university.Student s
JOIN university.Enrollment e ON s.student_id = e.student_id
JOIN university.Section k ON e.section_id = k.section_id
JOIN university.Course c ON k.course_id = c.course_id
WHERE c.course_code = 'CSE3153'
EXCEPT
SELECT s.first_name, s.last_name
FROM university.Student s
JOIN university.Enrollment e ON s.student_id = e.student_id
JOIN university.Section k ON e.section_id = k.section_id
JOIN university.Course c ON k.course_id = c.course_id
WHERE k.term = '2026FA'