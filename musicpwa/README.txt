WAVEBOX — Local Music PWA
=========================

HOW TO INSTALL ON YOUR PHONE
------------------------------

Option A: Run a local server on your computer
1. Put this entire folder on your computer
2. Run: python3 -m http.server 8080
3. Find your computer's local IP (e.g. 192.168.1.10)
4. On your phone, open Chrome/Safari and go to: http://192.168.1.10:8080
5. Tap the browser menu → "Add to Home Screen"
6. Done! Open Wavebox from your home screen like a real app.

Option B: Host it free on GitHub Pages
1. Create a GitHub account
2. New repo → upload all files in this folder
3. Settings → Pages → Deploy from main branch
4. Visit https://yourusername.github.io/yourrepo
5. Open on your phone → Add to Home Screen

Option C: Use Netlify Drop (easiest)
1. Go to https://app.netlify.com/drop
2. Drag this entire folder onto the page
3. You get a live URL instantly
4. Open on phone → Add to Home Screen

FEATURES
---------
• Import MP3, MP4, M4A, OGG, FLAC, WAV, AAC files
• Automatic "Artist - Title" parsing from filenames
• Browse by Songs, Artists, Playlists
• Liked Songs ❤️
• Create custom playlists
• Shuffle & Repeat (off / all / one)
• Seek bar, volume control
• Mini player + full screen player
• Works offline after first load (PWA)
• Saves playlist data between sessions

TIPS
-----
• Name your files "Artist - Song Title.mp3" for best results
• Files must be re-imported each session (browser security)
  but your playlists and likes are saved automatically
• For persistent file access, use a Chromium browser with
  the File System Access API (Chrome/Edge on Android)
