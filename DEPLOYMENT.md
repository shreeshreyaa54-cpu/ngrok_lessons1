# Deployment Guide: FastAPI on Vercel with Postgres

This guide outlines the steps to deploy your FastAPI application to Vercel and connect it to a Vercel Postgres database.

## Prerequisites

-   A [GitHub](https://github.com/) account.
-   A [Vercel](https://vercel.com/) account.
-   [Vercel CLI](https://vercel.com/docs/cli) (optional).

## Step 1: Push to GitHub

1.  Initialize a git repository if you haven't already:
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    ```
2.  Create a new repository on GitHub.
3.  Link your local repository to GitHub and push (replace `<username>/<repo>` with yours):
    ```bash
    git remote add origin https://github.com/<username>/<repo>.git
    git branch -M main
    git push -u origin main
    ```

## Step 2: Create a Vercel Project

1.  Log in to your [Vercel Dashboard](https://vercel.com/dashboard).
2.  Click **"Add New..."** -> **"Project"**.
3.  Import the GitHub repository you just pushed.

## Step 3: Configure Project

1.  **Framework Preset**: Select **Other**.
2.  **Root Directory**: Keep as `./`.
3.  **Build Command**: Vercel usually detects this, but since we are using Python and `vercel.json`, you can leave the UI build settings empty.
4.  **Environment Variables**:
    -   You will need to set `DATABASE_URL` later (see Step 4).
    -   Add any other env vars from your `.env` file (e.g., `PROJECT_NAME`, `API_V1_STR` if you changed them).

5.  Click **"Deploy"**. (The initial deployment might fail if it tries to connect to the DB before it's set up. Don't worry).

## Step 4: Add Vercel Postgres

1.  Go to the **Storage** tab in your Vercel project dashboard.
2.  Click **"Connect Store"** -> **"Create New"** -> **"Postgres"**.
3.  Give it a name and region.
4.  Once created, go to the **Settings** -> **Environment Variables** tab of your project.
5.  You should see that Vercel automatically added variables like `POSTGRES_URL`, `POSTGRES_USER`, etc.
6.  **Important**: Our application expects `DATABASE_URL`.
    -   Check if `POSTGRES_URL` is already there. Vercel often provides this.
    -   If your app specifically needs `DATABASE_URL`, just create a new environment variable named `DATABASE_URL` and copy the value from `POSTGRES_URL`.
    -   Alternatively, update your `app/core/config.py` to look for `POSTGRES_URL` as well.

## Step 5: Redeploy (if needed)

1.  If the first deployment failed or if you added variables after deployment, go to the **Deployments** tab.
2.  Click the three dots on the latest commit and select **"Redeploy"**.
3.  Tick "Redeploy with existing build cache" (usually fine).

## Step 6: Verify Deployment

1.  Once the interaction finishes, click on the **Domain** provided by Vercel (e.g., `https://your-project.vercel.app`).
2.  Navigate to `/docs` to see the Swagger UI.
3.  Test the `/api/v1/users` endpoint. It should now be connected to the Vercel Postgres database!

## Troubleshooting

-   **Database Connection Error**: Check your `DATABASE_URL` in Vercel Environment Variables. Ensure it starts with `postgresql://`.
-   **Missing Modules**: Ensure `requirements.txt` is in the root and contains all packages (`fastapi`, `uvicorn`, `sqlalchemy`, `psycopg2-binary`, etc.).
