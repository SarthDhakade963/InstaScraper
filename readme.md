# 📸 InstaScraper (Instaloader-Based) — *Deprecated*

> ⚠️ **This project is deprecated and kept for learning purposes only.**
> It no longer works reliably due to Instagram platform changes.

---

## 📌 Project Overview

**InstaScraper** was an early attempt to scrape Instagram profile posts using the popular Python library **Instaloader**.

The goal was simple:

* Scrape all posts from a public Instagram profile
* Extract likes, comments, captions, timestamps
* Export data to CSV / JSON
* Avoid browser automation

At the time, Instaloader was one of the most widely used tools for Instagram scraping.

---

## 🧠 How This Scraper Worked

This scraper relied entirely on **Instaloader**, which internally:

1. Logged in using a username/password or saved session
2. Called **Instagram’s private API endpoints**
3. Parsed timeline data returned by Instagram
4. Iterated over posts using cursor-based pagination

### Tech Stack

* Python
* Instaloader
* HTTP-based API scraping
* No browser automation

---

## ❌ Why This Scraper No Longer Works

Instagram has **significantly changed its backend and anti-bot strategy**.
As a result, this approach fails for multiple technical reasons.

### 1️⃣ Instagram Blocked Instaloader’s API Access

Instaloader depends on **undocumented private endpoints**.

Instagram now aggressively blocks:

* Repeated API calls
* Non-browser traffic
* Known Instaloader signatures

Result:

* `ConnectionException`
* `Please wait a few minutes`
* Silent empty responses
* Random 403 / 429 errors

---

### 2️⃣ Rate Limiting Is Extremely Aggressive

Even with:

* Saved sessions
* Slow scraping
* Backoff logic

Instagram quickly detects:

* Sequential post fetching
* Profile-wide crawling
* Non-human request patterns

Result:

* Scraper pauses indefinitely
* Requires hours between retries
* Impossible to scrape large profiles reliably

---

### 3️⃣ Pagination Is No Longer Stable

Older flows:

* `profile.get_posts()`
* Cursor-based iteration

Now:

* Posts randomly stop loading
* Pagination breaks mid-way
* Large profiles (>1k posts) never fully scrape

Result:

* Incomplete datasets
* Missing posts without errors

---

### 4️⃣ Reels & Views Are Inaccessible

Instaloader:

* Cannot reliably detect Reels
* Cannot extract view counts
* Returns inconsistent media metadata

Instagram now renders:

* Views dynamically
* Reels via frontend GraphQL only
* Conditional media fields

---

### 5️⃣ High Ban / Flag Risk

Using Instaloader today risks:

* Temporary IP blocks
* Account verification prompts
* Shadow restrictions
* Session invalidation

This makes it **unsafe for real-world usage**.

---

## 📉 Summary of Limitations

| Feature               | Status         |
| --------------------- | -------------- |
| Scrape public posts   | ❌ Unreliable   |
| Scrape large profiles | ❌ Fails        |
| Reels support         | ❌ Broken       |
| View counts           | ❌ Not possible |
| Rate-limit safe       | ❌ No           |
| Future-proof          | ❌ No           |

---

## 🧪 Why This Repo Still Exists

This project is preserved because:

* It shows **early scraping approaches**
* It explains **why API scraping fails**
* It documents **Instagram’s evolution**
* It motivated a better solution

This repo represents an important **learning milestone**.

---

## ✅ The Solution: InstaProbe (Playwright + GraphQL)

Instagram scraping **only works reliably today** when you:

* Use a **real browser**
* Let Instagram load data naturally
* Intercept **GraphQL network responses**
* Avoid private APIs entirely

That’s exactly why **InstaProbe** was built.

---

## 🚀 InstaProbe — The Modern Replacement

**InstaProbe** is a **fully rewritten scraper** that:

* Uses Playwright (real Chromium browser)
* Listens to GraphQL responses
* Scrapes *all posts reliably*
* Stops automatically at timeline end
* Exports clean JSON + CSV
* Avoids fragile endpoints

### 🔗 GitHub Repository

👉 **[https://github.com/SarthDhakade963/InstaProbe](https://github.com/SarthDhakade963/InstaProbe)**

---

## 🏁 Final Note

> **Instaloader-based scraping is no longer viable for production use.**

If you’re serious about Instagram data extraction in 2025+:

* Browser automation + GraphQL interception is the only stable path
* InstaProbe reflects that reality

---


