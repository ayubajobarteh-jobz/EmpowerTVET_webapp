---
description: How to make changes and deploy them to the live website
---

# Deploying Changes to EmpowerTVET.com

Your website uses **Continuous Deployment** with Render. This means that every time you push code to the `main` branch on GitHub, Render automatically builds and deploys the new version.

## 1. Make Your Changes
Edit the files you need to change (e.g., updating text, adding images, fixing bugs).

## 2. Test Locally
Run the development server to verify your changes:
```bash
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) to check your work.

## 3. Commit Your Changes
Once you are happy with the changes, save them to git:
```bash
git add .
git commit -m "Description of what you changed"
```

## 4. Deploy (Push to GitHub)
Sending your changes to GitHub triggers the deployment:
```bash
git push origin main
```

## 5. Verify Deployment
- Go to your [Render Dashboard](https://dashboard.render.com).
- You will see a new deployment start automatically.
- Once it says "Deploy Succeeded", check your live site at [empowertvet.com](https://empowertvet.com).

> [!NOTE]
> If a deployment fails, check the "Logs" tab in Render to see what went wrong.
