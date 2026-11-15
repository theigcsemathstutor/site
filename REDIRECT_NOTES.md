# Redirect Configuration Notes

## Current Setup (Active)

**File:** `_redirects` (Option A - Full redirects)

### What it does:
1. ✅ www → non-www (forced)
2. ✅ /index.html → /
3. ✅ All .html files → clean URLs (including nested: /folder/page.html → /folder/page)
4. ✅ Trailing slashes → no trailing slash

### What happens:
- `/about-me-and-fees` → 200 (canonical)
- `/about-me-and-fees.html` → 301 redirect to `/about-me-and-fees`
- `/about-me-and-fees/` → 301 redirect to `/about-me-and-fees`
- `www.site.com/page` → 301 redirect to `site.com/page`

---

## Backup Option

**File:** `_redirects.backup` (Option B - Safe mode)

If Option A causes issues:
```bash
mv _redirects _redirects.full
mv _redirects.backup _redirects
```

This keeps .html files accessible (both return 200, canonical tags handle SEO).

---

## Case Sensitivity - SOLVED ✅

### Edge Function Enabled:
**File:** `netlify/edge-functions/lowercase-redirect.js`

Automatically redirects ANY uppercase letters in URLs to lowercase:
- `/About-Me-And-Fees` → 301 to `/about-me-and-fees`
- `/IGCSE-Topics` → 301 to `/igcse-topics`
- `/about-me` → No redirect (already lowercase)

### How it works:
1. Edge Function runs FIRST (on Netlify's CDN edge)
2. Checks if URL contains uppercase
3. If yes → 301 redirect to lowercase
4. If no → Continue to _redirects and Pretty URLs

### Performance:
- Runs at CDN edge (fast, no server roundtrip)
- Excludes static assets (PDFs, images) for efficiency
- Cached with max-age for subsequent requests

---

## Testing Checklist

Once deployed to Netlify:

### Test these URLs:
- [ ] `https://theigcsemathstutor.com/` → 200
- [ ] `https://www.theigcsemathstutor.com/` → 301 to non-www
- [ ] `https://theigcsemathstutor.com/index.html` → 301 to `/`
- [ ] `https://theigcsemathstutor.com/about-me-and-fees` → 200
- [ ] `https://theigcsemathstutor.com/about-me-and-fees.html` → 301 to clean
- [ ] `https://theigcsemathstutor.com/about-me-and-fees/` → 301 to clean
- [ ] `https://theigcsemathstutor.com/igcse-past-papers?ref=home` → 200 (preserves query)
- [ ] Check canonical tag on page points to clean URL

### If issues occur:
1. Check Netlify deploy logs
2. Test with `curl -I https://theigcsemathstutor.com/page.html` to see redirect
3. Swap to backup _redirects if needed

---

## Files Summary

- `netlify.toml` - Enables Pretty URLs
- `_redirects` - Active redirect rules (Option A)
- `_redirects.backup` - Safe fallback (Option B)
- `sitemap.xml` - All clean URLs, updated 2026-10-15
- All HTML files - Canonical tags point to clean URLs
