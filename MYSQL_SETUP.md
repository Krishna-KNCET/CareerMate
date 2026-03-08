# MySQL Setup for CareerMate

## Step 1: Install MySQL Community Server

Download from: https://dev.mysql.com/downloads/mysql/

Or install via Chocolatey (Windows):
```powershell
choco install mysql
```

## Step 2: Start MySQL Service

In PowerShell (Admin):
```powershell
Start-Service MySQL80
```

Or check available services:
```powershell
Get-Service *mysql*
```

## Step 3: Create Database and User

Open Command Prompt or PowerShell and run:
```bash
mysql -u root -p
```

Then in MySQL:
```sql
CREATE DATABASE IF NOT EXISTS user_db;
USE user_db;
SHOW TABLES;
```

## Step 4: Set Environment Variables

In PowerShell, before running the app:
```powershell
set DB_HOST=localhost
set DB_USER=root
set DB_PASS=yourpassword
set DB_NAME=user_db
```

## Step 5: Run the Flask App

```powershell
python app.py
```

## Step 6: View Database in MySQL

In PowerShell:
```bash
mysql -u root -p user_db
```

View tables:
```sql
SHOW TABLES;
SELECT * FROM users;
SELECT * FROM resources;
SELECT * FROM tracker;
```

## Alternative: View Database with GUI

Install **MySQL Workbench** (free):
https://www.mysql.com/products/workbench/

Or use **DBeaver** (free):
https://dbeaver.io/

## Docker Alternative (Quickest)

If you have Docker installed:
```powershell
docker run --name careermate-mysql -p 3306:3306 -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=user_db -d mysql:8
set DB_HOST=127.0.0.1
set DB_USER=root
set DB_PASS=root
set DB_NAME=user_db
python app.py
```
