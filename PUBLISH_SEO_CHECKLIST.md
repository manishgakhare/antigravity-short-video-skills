# Publish & SEO Checklist (Google + GitHub Searchable)

1. Go to https://github.com/new and create a **Public** repository named:
   **`antigravity-short-video-skills`**
   - Description:
     `Open-source Antigravity short video skills for YouTube Shorts, Reels & 16:9 explainers — VO-synced GSAP motion graphics, Stickman B-roll, and high-CTR thumbnails.`
2. Replace `manishgakhare`, `YOUR_YOUTUBE_HANDLE`, and `YOUR_INSTAGRAM_HANDLE` in `README.md` and `index.html`.
3. Push live from PowerShell:

```powershell
cd C:\Users\Manish\Shorts\antigravity-short-video-skills
git init
git add .
git commit -m "Initial release: Antigravity Short Video Skills"
git branch -M main
git remote add origin https://github.com/manishgakhare/antigravity-short-video-skills.git
git push -u origin main
```

4. On GitHub repo page, click the **gear icon next to About** and add these **Topics** (critical for search ranking):
   `antigravity`, `short-video`, `youtube-shorts`, `instagram-reels`, `hyperframes`, `gsap`, `ai-video`, `thumbnail-generator`, `hindi`, `skill-md`

5. Enable **GitHub Pages** (`Settings → Pages → Deploy from a branch → main / (root) → Save`).
   Your Google-indexed landing page goes live at:
   `https://manishgakhare.github.io/antigravity-short-video-skills/`
