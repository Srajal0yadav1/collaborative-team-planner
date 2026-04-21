# Collaborative Team Planner

A task management application built with Python, SQL Server, and React.

## Features
- User authentication and role management
- Task creation and assignment
- Team collaboration workspace
- SQL-based data persistence

## Technologies Used
- **Backend**: Python
- **Database**: MS SQL Server (Stored Procedures, CRUD operations)
- **Frontend**: React (basic UI)
- **Tools**: Visual Studio, VS Code

## Database Schema
- Users (user_id, name, email, role)
- Teams (team_id, team_name)
- Tasks (task_id, task_name, status, assigned_to)
- UserTeams (junction table for many-to-many relationship)

## What I Learned
- Designing normalized database schemas
- Writing stored procedures for complex operations
- Implementing parameterized queries to prevent SQL injection
- Building RESTful APIs for data communication

## Setup Instructions
1. Install MS SQL Server
2. Run database_setup.sql to create tables
3. Install Python dependencies: `pip install -r requirements.txt`
4. Run the application: `python app.py`

---

**Note**: This was a learning project built with guidance from documentation and AI tools.
