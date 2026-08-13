# sql-python-console-project
Intro to Databases final project. Includes SQL schemas, sample data and python console application for reading and modifying DB

# Intro to DB Final Project

## Overview
This project is a console-based maintenance management system built using Python 3.12 and Microsoft SQL Server. It demonstrates full CRUD functionality, SQL joins, exception handling, and object‑oriented programming principles. The application connects to a SQL Server database using pyodbc and allows maintainers to view aircraft, add or remove components, update flight hours, and generate inspection logs.

## Features
- SQL schema creation
- Insert, update, delete, and query operations
- Python console interface
- Error handling and input validation

## Technologies
- Microsoft SQL Server
- Python 3.11

## Key Features
-Database Connection Handling  
    Uses pyodbc with proper exception handling to ensure the application only runs when a valid SQL Server connection is established.
- Object-Oriented Design  
    The aviation_maint class encapsulates all database operations and menu logic.
- CRUD Operations
  - Create: Add new components
  - Read: View aircraft and components
  - Update: Modify aircraft flight hours
  - Delete: Remove components
- JOIN & GROUP BY Reporting  
    The inspection log aggregates maintainer activity using SQL joins and grouping.
- Console Menu System  
    Users can repeatedly perform actions until choosing to exit.

## How to Run
1. Import the SQL file into your database.
2. Run `python console.py`.
3. Use menu options to interact with the database.

