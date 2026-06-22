# How to Upload This Project to GitHub

## Option 1: Upload from GitHub Website

1. Go to GitHub.
2. Click the plus icon (+) in the top right.
3. Click **New repository**.
4. Repository name:

```text
aws-sales-analytics-dashboard
```

5. Set visibility to Public.
6. Do not add a README because this project already includes one.
7. Click **Create repository**.
8. Click **uploading an existing file**.
9. Drag all project files and folders into GitHub.
10. Click **Commit changes**.

## Option 2: Upload with Git Commands

Open Terminal or Git Bash inside the project folder and run:

```bash
git init
git add .
git commit -m "Initial AWS sales analytics dashboard project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/aws-sales-analytics-dashboard.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.
