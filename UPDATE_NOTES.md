Updates applied to UI (no backend changes)

Files updated:
- templates/index.html: Replaced dashboard-style metrics on the home page with an `Account` profile and an honest activity summary; shows the empty-state message: "No activity yet. Start learning to see progress here." when the user has no activity.
- templates/dashboard.html: Kept dashboard layout but replaced misleading/fake labels, clarified metrics to be sourced from real tracker records, renamed "Learning Time" → "Sessions Logged", and ensured empty states display clearly.
- tools/fetch_pages.py: Test renderer used to save `test_index.html` and `test_dashboard.html` for verification.
- tools/apply_ui_updates.py: Script added to re-apply the UI updates if needed.

Why no git commit?
- The environment does not have Git installed (`git` command not found). Install Git locally and then run the git commands below to commit the changes.

Suggested git commands to run locally:

    git init                # only if repo not yet a git repo
    git config user.name "Your Name"
    git config user.email "you@example.com"
    git add templates/index.html templates/dashboard.html tools/fetch_pages.py
    git commit -m "Improve homepage and dashboard UI to show real user data and honest empty states"

Verification artifacts produced:
- test_index.html
- test_dashboard.html

If you want a portable patch file instead, tell me and I'll generate `ui_updates.patch` for you to apply elsewhere.